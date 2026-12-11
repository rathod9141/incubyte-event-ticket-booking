from datetime import datetime, timezone
from contextlib import asynccontextmanager
from decimal import Decimal
from fastapi import Depends, FastAPI, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy import and_, or_, select

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload
from .config import settings
from .database import Base, engine, get_db, SessionLocal
from .models import Booking, Event, User
from .schemas import (BookingOut, EventIn, EventOut, LoginIn, RegisterIn, SeatsIn,
                      TicketsIn, TokenOut, UserOut)
from .security import create_access_token, decode_subject, hash_password, verify_password

Base.metadata.create_all(bind=engine)

def ensure_configured_admin():
    db = SessionLocal()
    try:
        email = settings.admin_email.lower()
        if email and settings.admin_password and not db.scalar(select(User).where(User.email == email)):
            db.add(User(name="Administrator", email=email, password_hash=hash_password(settings.admin_password), is_admin=True))
            db.commit()
    finally:
        db.close()

@asynccontextmanager
async def lifespan(_app):
    ensure_configured_admin()
    yield

app = FastAPI(title="Event Ticket Booking API", version="1.0.0", description="Incubyte TDD Kata", lifespan=lifespan)
origins = [x.strip() for x in settings.cors_origins.split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
oauth2 = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

def now_utc():
    return datetime.now(timezone.utc)

def aware(value: datetime):
    return value.replace(tzinfo=timezone.utc) if value.tzinfo is None else value.astimezone(timezone.utc)

def current_user(token: str = Depends(oauth2), db: Session = Depends(get_db)) -> User:
    try:
        user_id = int(decode_subject(token))
    except (ValueError, TypeError):
        raise HTTPException(status_code=401, detail="Invalid or expired authentication token")
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user

def admin_user(user: User = Depends(current_user)) -> User:
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Admin access required")
    return user

@app.get("/health")
def health():
    return {"status": "ok", "service": "event-ticket-booking-api"}

@app.post("/api/auth/register", response_model=UserOut, status_code=201)
def register(payload: RegisterIn, db: Session = Depends(get_db)):
    email = payload.email.lower()
    if db.scalar(select(User).where(User.email == email)):
        raise HTTPException(status_code=409, detail="An account with this email already exists")
    user = User(name=payload.name.strip(), email=email, password_hash=hash_password(payload.password))
    db.add(user)
    try:
        db.commit()
        db.refresh(user)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="An account with this email already exists")
    return user

@app.post("/api/auth/login", response_model=TokenOut)
def login(payload: LoginIn, db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.email == payload.email.lower()))
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    return TokenOut(access_token=create_access_token(str(user.id)))

@app.get("/api/auth/me", response_model=UserOut)
def me(user: User = Depends(current_user)):
    return user

@app.post("/api/events", response_model=EventOut, status_code=201)
def create_event(payload: EventIn, db: Session = Depends(get_db), _: User = Depends(admin_user)):
    if db.scalar(select(Event).where(Event.event_code == payload.event_code)):
        raise HTTPException(status_code=409, detail="Event code already exists")
    event = Event(**payload.model_dump())
    db.add(event)
    try:
        db.commit(); db.refresh(event)
    except IntegrityError:
        db.rollback(); raise HTTPException(status_code=409, detail="Event code already exists")
    return event

@app.get("/api/events", response_model=list[EventOut])
def list_events(db: Session = Depends(get_db), _: User = Depends(current_user)):
    events = db.scalars(select(Event).order_by(Event.starts_at)).all()
    return [event for event in events if aware(event.starts_at) > now_utc()]

@app.get("/api/events/search", response_model=list[EventOut])
def search_events(q: str | None = None, venue: str | None = None, category: str | None = None,
                  date_from: datetime | None = None, date_to: datetime | None = None,
                  min_price: Decimal | None = Query(default=None, ge=0),
                  max_price: Decimal | None = Query(default=None, ge=0),
                  db: Session = Depends(get_db), _: User = Depends(current_user)):
    if min_price is not None and max_price is not None and min_price > max_price:
        raise HTTPException(status_code=422, detail="min_price cannot exceed max_price")
    stmt = select(Event).where(Event.starts_at > now_utc())
    if q:
        pattern = f"%{q.strip()}%"
        stmt = stmt.where(or_(Event.name.ilike(pattern), Event.venue.ilike(pattern), Event.category.ilike(pattern)))
    if venue: stmt = stmt.where(Event.venue.ilike(f"%{venue}%"))
    if category: stmt = stmt.where(Event.category.ilike(f"%{category}%"))
    if date_from: stmt = stmt.where(Event.starts_at >= aware(date_from))
    if date_to: stmt = stmt.where(Event.starts_at <= aware(date_to))
    if min_price is not None: stmt = stmt.where(Event.ticket_price >= min_price)
    if max_price is not None: stmt = stmt.where(Event.ticket_price <= max_price)
    return db.scalars(stmt.order_by(Event.starts_at)).all()

@app.put("/api/events/{event_id}", response_model=EventOut)
def update_event(event_id: int, payload: EventIn, db: Session = Depends(get_db), _: User = Depends(admin_user)):
    event = db.get(Event, event_id)
    if not event: raise HTTPException(status_code=404, detail="Event not found")
    duplicate = db.scalar(select(Event).where(Event.event_code == payload.event_code, Event.id != event_id))
    if duplicate: raise HTTPException(status_code=409, detail="Event code already exists")
    for key, value in payload.model_dump().items(): setattr(event, key, value)
    try:
        db.commit(); db.refresh(event)
    except IntegrityError:
        db.rollback(); raise HTTPException(status_code=409, detail="Event code already exists")
    return event

@app.delete("/api/events/{event_id}", status_code=204)
def delete_event(event_id: int, db: Session = Depends(get_db), _: User = Depends(admin_user)):
    event = db.get(Event, event_id)
    if not event: raise HTTPException(status_code=404, detail="Event not found")
    if db.scalar(select(Booking).where(Booking.event_id == event_id)):
        raise HTTPException(status_code=409, detail="Cannot delete an event with booking history")
    db.delete(event); db.commit()

@app.post("/api/events/{event_id}/book", response_model=BookingOut, status_code=201)
def book_event(event_id: int, payload: TicketsIn, db: Session = Depends(get_db), user: User = Depends(current_user)):
    # Atomic conditional UPDATE prevents overselling when concurrent requests race.
    event = db.scalar(select(Event).where(Event.id == event_id).with_for_update())
    if not event: raise HTTPException(status_code=404, detail="Event not found")
    if aware(event.starts_at) <= now_utc(): raise HTTPException(status_code=400, detail="This event has already started")
    if event.seats_available < payload.tickets: raise HTTPException(status_code=409, detail="Not enough seats available")
    result = db.query(Event).filter(Event.id == event_id, Event.seats_available >= payload.tickets, Event.starts_at > now_utc()).update({Event.seats_available: Event.seats_available - payload.tickets}, synchronize_session=False)
    if result != 1:
        db.rollback(); raise HTTPException(status_code=409, detail="Not enough seats available or event has started")
    booking = Booking(user_id=user.id, event_id=event_id, tickets=payload.tickets,
                      total_price=Decimal(str(event.ticket_price)) * payload.tickets, status="confirmed")
    db.add(booking); db.commit(); db.refresh(booking)
    return db.scalar(select(Booking).options(joinedload(Booking.event)).where(Booking.id == booking.id))

@app.post("/api/events/{event_id}/add-seats", response_model=EventOut)
def add_seats(event_id: int, payload: SeatsIn, db: Session = Depends(get_db), _: User = Depends(admin_user)):
    event = db.get(Event, event_id)

    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    if aware(event.starts_at) <= now_utc():
        raise HTTPException(
            status_code=400,
            detail="Cannot add seats to an event that has already started"
        )

    event.seats_available += payload.seats
    db.commit()
    db.refresh(event)
    return event

@app.get("/api/bookings/me", response_model=list[BookingOut])
def my_bookings(db: Session = Depends(get_db), user: User = Depends(current_user)):
    return db.scalars(select(Booking).options(joinedload(Booking.event)).where(Booking.user_id == user.id).order_by(Booking.booked_at.desc())).unique().all()

@app.post("/api/bookings/{booking_id}/cancel", response_model=BookingOut)
def cancel_booking(booking_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    booking = db.scalar(select(Booking).options(joinedload(Booking.event)).where(Booking.id == booking_id).with_for_update())
    if not booking: raise HTTPException(status_code=404, detail="Booking not found")
    if booking.user_id != user.id: raise HTTPException(status_code=403, detail="You can only cancel your own bookings")
    if booking.status == "cancelled": raise HTTPException(status_code=409, detail="Booking has already been cancelled")
    if aware(booking.event.starts_at) <= now_utc(): raise HTTPException(status_code=400, detail="Bookings cannot be cancelled after the event starts")
    # Conditional state transition makes repeat/concurrent cancellation idempotently fail.
    changed = db.query(Booking).filter(Booking.id == booking_id, Booking.status == "confirmed").update({Booking.status: "cancelled"}, synchronize_session=False)
    if changed != 1:
        db.rollback()
        raise HTTPException(status_code=409, detail="Booking has already been cancelled")
    db.query(Event).filter(Event.id == booking.event_id).update({Event.seats_available: Event.seats_available + booking.tickets}, synchronize_session=False)
    db.commit()
    return db.scalar(select(Booking).options(joinedload(Booking.event)).where(Booking.id == booking_id))
