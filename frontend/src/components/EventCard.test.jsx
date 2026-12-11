import { render, screen } from '@testing-library/react'
import { describe, expect, it, vi } from 'vitest'
import EventCard from './EventCard'

describe('EventCard', () => {
  it('shows event details and enables booking when seats remain', () => {
    render(<EventCard event={{id:1,name:'Python Summit',event_code:'PY-01',category:'conference',venue:'Hyderabad',starts_at:'2030-01-01T10:00:00Z',ticket_price:'500',seats_available:4,description:'Meet builders'}} onBook={vi.fn()} />)
    expect(screen.getByText('Python Summit')).toBeInTheDocument()
    expect(screen.getByRole('button',{name:'Book tickets'})).toBeEnabled()
  })
  it('disables booking when sold out', () => {
    render(<EventCard event={{id:1,name:'Sold Out',event_code:'SO-01',category:'concert',venue:'Arena',starts_at:'2030-01-01T10:00:00Z',ticket_price:'500',seats_available:0,description:''}} onBook={vi.fn()} />)
    expect(screen.getByRole('button',{name:'Sold out'})).toBeDisabled()
  })
})
