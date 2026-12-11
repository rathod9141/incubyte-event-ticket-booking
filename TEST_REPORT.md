# Test report

## Backend

Command executed: `cd backend && pytest -q`

**Result: 9 passed.** Executed in the provided build environment using Python 3.13. No test failures or warnings were reported in the final run.

Coverage includes registration/login and duplicate email, admin authorization, duplicate event codes, ticket quantity validation, insufficient inventory, booking totals and seat deduction, cancellation and seat restoration, repeated cancellation, booking ownership, event search, adding seats, duplicate-code update rejection, booking past events and cancellation after event start.

## Frontend

Commands to execute before submission: `cd frontend && npm install && npm test && npm run build`.

**Result: Not executed here.** The build environment could not reach the npm registry, so frontend dependencies could not be installed. Run the commands locally and record the actual result before submitting.

## Manual acceptance checks

- [ ] Register and log in as a normal user.
- [ ] Confirm a normal user cannot create or modify events.
- [ ] Log in as admin and create an event.
- [ ] Reject duplicate event code.
- [ ] Search by event name, venue, category, date and price.
- [ ] Book available tickets and verify seat count changes.
- [ ] Reject invalid quantity and overbooking without changing seats.
- [ ] Reject booking after event start.
- [ ] Cancel own booking before event start and verify seat restoration.
- [ ] Reject cancellation by another user, repeat cancellation and cancellation after event start.
- [ ] Verify persistence after backend restart.
- [ ] Verify production deployment, CORS and PostgreSQL persistence.
