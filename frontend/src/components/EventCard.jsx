import { CalendarDays, MapPin, Ticket } from 'lucide-react'
export default function EventCard({ event, onBook }) {
  const started = new Date(event.starts_at) <= new Date()
  const date = new Date(event.starts_at).toLocaleString([], { dateStyle: 'medium', timeStyle: 'short' })
  return <article className="event-card"><div className="event-art"><span>{event.category}</span><Ticket size={42}/><small>{event.event_code}</small></div><div className="event-content"><div className="event-meta"><span><CalendarDays size={14}/>{date}</span><span><MapPin size={14}/>{event.venue}</span></div><h3>{event.name}</h3><p>{event.description || 'A great experience is waiting. Reserve your place today.'}</p><div className="event-bottom"><div><strong>₹{Number(event.ticket_price).toLocaleString('en-IN')}</strong><small>{event.seats_available} seats left</small></div><button className="small-btn" disabled={!event.seats_available || started} onClick={()=>onBook(event)}>{started?'Started':event.seats_available?'Book tickets':'Sold out'}</button></div></div></article>
}
