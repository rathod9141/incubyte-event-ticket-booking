from datetime import datetime, timedelta, timezone
from conftest import TestingSession
from app.models import User
from app.security import hash_password


def auth(token): return {"Authorization": f"Bearer {token}"}

def create_admin(client):
    db = TestingSession()
    admin = User(name="Admin", email="admin-test@example.com", password_hash=hash_password("AdminPass123"), is_admin=True)
    db.add(admin); db.commit(); db.refresh(admin); db.close()
    token = client.post("/api/auth/login", json={"email":"admin-test@example.com","password":"AdminPass123"}).json()["access_token"]
    return token

def event_payload(code="EVT-001", seats=5):
    return {"event_code":code,"name":"Python Summit","venue":"Hyderabad Hall","category":"conference","starts_at":(datetime.now(timezone.utc)+timedelta(days=10)).isoformat(),"ticket_price":"500.00","seats_available":seats,"description":"A technology event"}

def test_register_login_and_duplicate_email(client):
    body = {"name":"A User","email":"a@example.com","password":"Password123"}
    assert client.post("/api/auth/register", json=body).status_code == 201
    assert client.post("/api/auth/register", json=body).status_code == 409
    assert client.post("/api/auth/login", json={"email":"a@example.com","password":"wrongpass"}).status_code == 401
    assert "access_token" in client.post("/api/auth/login", json={"email":"a@example.com","password":"Password123"}).json()

def test_admin_only_and_unique_event_code(client, user_token):
    assert client.post("/api/events", json=event_payload(), headers=auth(user_token)).status_code == 403
    admin = create_admin(client)
    assert client.post("/api/events", json=event_payload(), headers=auth(admin)).status_code == 201
    assert client.post("/api/events", json=event_payload(), headers=auth(admin)).status_code == 409

def test_booking_deducts_seats_and_rejects_invalid_or_oversized(client, user_token):
    admin = create_admin(client)
    event = client.post("/api/events", json=event_payload(), headers=auth(admin)).json()
    assert client.post(f"/api/events/{event['id']}/book", json={"tickets":0}, headers=auth(user_token)).status_code == 422
    assert client.post(f"/api/events/{event['id']}/book", json={"tickets":6}, headers=auth(user_token)).status_code == 409
    booked = client.post(f"/api/events/{event['id']}/book", json={"tickets":2}, headers=auth(user_token))
    assert booked.status_code == 201 and booked.json()["total_price"] == "1000.00"
    refreshed = client.get("/api/events", headers=auth(user_token)).json()[0]
    assert refreshed["seats_available"] == 3

def test_cancel_restores_seats_and_cannot_cancel_twice(client, user_token):
    admin = create_admin(client)
    event = client.post("/api/events", json=event_payload(), headers=auth(admin)).json()
    booking = client.post(f"/api/events/{event['id']}/book", json={"tickets":2}, headers=auth(user_token)).json()
    cancelled = client.post(f"/api/bookings/{booking['id']}/cancel", headers=auth(user_token))
    assert cancelled.status_code == 200 and cancelled.json()["status"] == "cancelled"
    assert client.post(f"/api/bookings/{booking['id']}/cancel", headers=auth(user_token)).status_code == 409
    refreshed = client.get("/api/events", headers=auth(user_token)).json()[0]
    assert refreshed["seats_available"] == 5

def test_only_owner_can_cancel(client, user_token):
    admin = create_admin(client)
    event = client.post("/api/events", json=event_payload(), headers=auth(admin)).json()
    booking = client.post(f"/api/events/{event['id']}/book", json={"tickets":1}, headers=auth(user_token)).json()
    client.post("/api/auth/register", json={"name":"Other User","email":"other@example.com","password":"Password123"})
    other = client.post("/api/auth/login", json={"email":"other@example.com","password":"Password123"}).json()["access_token"]
    assert client.post(f"/api/bookings/{booking['id']}/cancel", headers=auth(other)).status_code == 403

def test_event_search(client, user_token):
    admin = create_admin(client)
    client.post("/api/events", json=event_payload(), headers=auth(admin))
    result = client.get("/api/events/search?q=Python&min_price=400&max_price=600", headers=auth(user_token))
    assert result.status_code == 200 and len(result.json()) == 1

def test_add_seats_and_update_event_with_duplicate_code_rejected(client, user_token):
    admin = create_admin(client)
    first = client.post("/api/events", json=event_payload("EVT-A", 2), headers=auth(admin)).json()
    second = client.post("/api/events", json=event_payload("EVT-B", 2), headers=auth(admin)).json()
    assert client.post(f"/api/events/{first['id']}/add-seats", json={"seats":10}, headers=auth(admin)).json()["seats_available"] == 12
    duplicate_payload = event_payload("EVT-B", 2)
    assert client.put(f"/api/events/{first['id']}", json=duplicate_payload, headers=auth(admin)).status_code == 409
    assert client.delete(f"/api/events/{second['id']}", headers=auth(user_token)).status_code == 403

def test_past_event_cannot_be_booked(client, user_token):
    admin = create_admin(client)
    payload = event_payload("EVT-PAST", 3)
    payload["starts_at"] = (datetime.now(timezone.utc)-timedelta(days=1)).isoformat()
    event = client.post("/api/events", json=payload, headers=auth(admin)).json()
    response = client.post(f"/api/events/{event['id']}/book", json={"tickets":1}, headers=auth(user_token))
    assert response.status_code == 400

def test_cannot_cancel_after_event_starts(client, user_token):
    admin = create_admin(client)
    event = client.post("/api/events", json=event_payload("EVT-CANCEL", 3), headers=auth(admin)).json()
    booking = client.post(f"/api/events/{event['id']}/book", json={"tickets":1}, headers=auth(user_token)).json()
    db = TestingSession()
    from app.models import Event
    stored = db.get(Event, event["id"])
    stored.starts_at = datetime.now(timezone.utc)-timedelta(minutes=1)
    db.commit(); db.close()
    assert client.post(f"/api/bookings/{booking['id']}/cancel", headers=auth(user_token)).status_code == 400

def test_cannot_add_seats_after_event_starts(client):
    admin = create_admin(client)
    payload = event_payload("EVT-PAST-SEATS", 5)
    payload["starts_at"] = (datetime.now(timezone.utc)-timedelta(days=1)).isoformat()
    event = client.post("/api/events", json=payload, headers=auth(admin)).json()

    response = client.post(
        f"/api/events/{event['id']}/add-seats",
        json={"seats": 10},
        headers=auth(admin)
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Cannot add seats to an event that has already started"
