# Architecture Context

## Stack
| Layer | Technology | Role |
|---|---|---|
| Frontend | HTML, CSS, JavaScript (existing) | Owner UI, hosted on Netlify |
| Backend | Python, FastAPI | API, auth, redirect, QR generation |
| Database | PostgreSQL | Users, businesses, links, scans, reviews |
| Migrations | Alembic (proposed) | Schema changes |
| QR | segno (proposed) | PNG and SVG output |
| Jobs | Scheduled worker (M8 only) | Google review sync |

## System Boundaries
Proposed layout; adjust to the existing frontend.
- `frontend/` — static pages, styles, API calls. No secrets.
- `backend/app/routers/` — HTTP endpoints only.
- `backend/app/services/` — QR, link validation, analytics, Google client.
- `backend/app/models/` — database models and queries.

## Request Paths
- Dashboard: browser → Netlify → `/api/*` proxy rewrite → FastAPI. Same origin keeps cookies simple.
- Scan: phone → `https://<redirect-domain>/r/{code}?s=qr` → FastAPI → log scan → 302 to Google.

The redirect domain is printed inside every QR code. Current decision: use the Netlify subdomain for development and early tests, then replace it with a domain you control before any business prints production QR codes.

## Storage Model
- `users`: id, email, password_hash, created_at
- `businesses`: id, owner_id, name, timezone
- `links`: id, business_id, code (random, unique), google_url, active
- `scans`: id, link_id, created_at, source (qr or link), visitor_hash, is_bot
- `google_connections` (M8): business_id, encrypted refresh token, location id, status, last_synced_at
- `reviews` (M8): business_id, google_review_id (unique), rating, text, reviewer_name, created_at, updated_at, fetched_at

QR images are generated on request, not stored.

## Auth and Access Model
- Email and password, hashed with Argon2id.
- Session in an HttpOnly, Secure, SameSite=Lax cookie.
- One owner per business. Every business query filters by the signed-in owner.
- `/r/{code}` is public.

## Invariants
1. Never redirect to a host outside the Google allowlist.
2. Never count a scan as a review.
3. Never show review data that was not retrieved from an authorized source.
4. Never filter customers by sentiment before sending them to Google.
5. A scan-logging failure must not block the redirect.
6. Never store raw IP addresses or plain-text Google tokens.
