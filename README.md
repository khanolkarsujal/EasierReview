# EasierReview / Easier Reviews

Tracked QR codes that send customers straight to a business's official Google review page.

EasierReview is a small SaaS for local businesses in India — salons, cafés, restaurants, clinics, workshops, and other service businesses. The owner pastes a Google review link, gets a tracked QR code, places it at the counter, and sees how often it is scanned. Customers always submit their review on Google; EasierReview never posts, writes, filters, or incentivizes reviews.

## Live deployment

| Resource | URL | Status |
| --- | --- | --- |
| Landing / app entry | <https://easierreview.netlify.app/> | Live static site |
| API base | <https://easierreview-api.onrender.com> | Live FastAPI service |
| API health | <https://easierreview-api.onrender.com/api/health> | Verified |
| Health via Netlify | <https://easierreview.netlify.app/api/health> | Verified rewrite |
| Source | <https://github.com/khanolkarsujal/EasierReview.git> | `main` branch |

Verified health response:

```json
{"status":"ok","service":"easierreview-api"}
```

The Netlify rewrite forwards `/api/*` to Render, so the browser uses a same-origin API path on the frontend domain. The `/r/*` rewrite is also configured, but the actual redirect endpoint is not built yet.

Render's API root does not serve a marketing page; use `/api/health` for checks.

## Current status

| Area | Status |
| --- | --- |
| Static landing page | Complete |
| Git repository and remote | Complete |
| FastAPI health endpoint | Complete and deployed |
| Postgres + SQLAlchemy configuration | Complete |
| Alembic setup | Complete; no domain migrations yet |
| Ruff + pytest | Passing locally (8 tests) |
| Netlify → Render API rewrite | Complete and verified |
| Supabase Auth (email/password) | Frontend pages + API token verification implemented; needs Supabase project keys configured |
| Login / signup / auth callback pages | Implemented as static pages |
| Demo account | Planned |
| Billing, QR generation, redirect, dashboard | Planned |

This repository is moving through **M2A Auth**. `/login`, `/signup`, and `/auth/callback` now exist. `/demo` is still a placeholder link until the temporary demo-account flow is built.

## What the tool is meant to do

### Owner flow

1. Sign up with email and password.
2. Add a business profile.
3. Paste the business's Google review share link and test it.
4. Generate a tracked QR code.
5. Download PNG/SVG or print a counter/wall sheet.
6. Open the dashboard and see scan counts.

### Customer flow

1. Customer scans the QR with a phone camera.
2. EasierReview logs the scan.
3. The phone is redirected directly to the business's Google review page.
4. The customer signs in to Google if needed and submits their own honest review.

There is no EasierReview page between the scan and Google.

### Honest metrics

- A scan is a scan, never a review.
- V1 shows scan activity only.
- No review data is displayed unless it is later retrieved from an authorized Google source.
- No testimonials, customer counts, or validated-result claims are presented as real metrics.
- The landing page phone preview uses clearly labelled demo data for illustration.

### Explicit non-goals

- No posting reviews for customers.
- No rating gating or sentiment filtering.
- No incentives for reviews.
- No claiming a scan became a review.
- No AI replies, CRM, marketing automation, or revenue attribution.
- No Google Business Profile review sync in V1; that requires API approval.

## Pricing and billing model

- First month free.
- Then ₹99/month.
- No permanent free plan.
- Payment setup is required at signup.
- Razorpay Subscriptions is the planned billing provider.
- Cancel anytime.
- Temporary demo accounts are exempt from billing.

Billing rules must be enforced on the server. Razorpay webhook signatures must be verified, and client-side payment status must never be trusted.

## Architecture

```text
Browser / phone
      |
      +--> Supabase Auth (email/password, session tokens)
      |
      v
Netlify (static frontend at repo root)
      |  /api/* rewrite (Authorization: Bearer <access_token>)
      v
Render web service (FastAPI, rootDir: backend)
      |
      v
Render managed Postgres
```

### Request paths

| Path | Flow |
| --- | --- |
| Auth | Browser → Supabase Auth → access token stored by Supabase JS client |
| Protected API | Browser → Netlify → `/api/*` with Bearer token → FastAPI verifies token |
| QR scan | Phone → `/r/{code}` → FastAPI logs scan → `302` to Google (planned) |

The redirect domain is printed inside every QR code. The current Netlify subdomain is temporary for development and early tests. Replace it with a domain you control before any business prints production QR codes.

### Stack

| Layer | Technology | Role |
| --- | --- | --- |
| Frontend | HTML, CSS, JavaScript | Static landing page and owner auth UI |
| Auth | Supabase Auth | Email/password signup, login, confirmation, session tokens |
| Backend | Python 3.11+, FastAPI | API, token verification, redirect, QR generation |
| Database | PostgreSQL | Business data (users/businesses/links/scans) on Render Postgres |
| ORM | SQLAlchemy + psycopg | Database access |
| Migrations | Alembic | Schema changes |
| Settings | pydantic-settings | Environment-based configuration |
| Hosting | Netlify + Render | Static site and API/database |
| Planned QR | segno | PNG and SVG output |
| Planned jobs | Scheduled worker | Later Google review sync |

## Repository layout

```text
.
├── index.html                 # Landing page markup
├── styles.css                 # Landing page styles and phone animation
├── script.js                  # FAQ, reveal, phone stepper, demo copy animation
├── netlify.toml               # Netlify publish path and rewrites
├── render.yaml                # Render Blueprint: API web service + Postgres
├── pyproject.toml             # Python project, Ruff, pytest config
├── .env.example               # Local environment template
├── assets/logo.svg            # Brand mark
├── fonts/                     # GeneralSans and Switzer variable fonts
├── login/index.html           # Login page (Supabase Auth)
├── signup/index.html          # Signup page (Supabase Auth)
├── auth/callback/index.html   # Email confirmation / OAuth callback handler
├── frontend/
│   ├── css/auth.css           # Shared auth page styles
│   └── js/
│       ├── config.js          # Public Supabase URL + publishable key
│       ├── supabase.js        # Supabase browser client
│       ├── auth-forms.js      # Signup/login form handling
│       ├── auth-callback.js   # Callback/session verification
│       └── api.js             # Shared same-origin API helper
├── backend/
│   ├── requirements.txt       # Runtime dependencies for Render
│   ├── alembic.ini            # Alembic configuration
│   ├── app/
│   │   ├── main.py            # FastAPI app entry point
│   │   ├── config.py          # Settings, Render URL normalization, Supabase config
│   │   ├── db.py              # Engine, session factory, declarative base
│   │   ├── deps.py            # Bearer-token auth dependency
│   │   ├── errors.py          # Stable JSON error responses
│   │   ├── routers/
│   │   │   ├── health.py      # Thin /health router
│   │   │   └── auth.py        # /api/auth/me
│   │   ├── services/
│   │   │   ├── health.py      # Health response logic
│   │   │   └── auth.py        # Supabase access-token verification
│   │   ├── schemas/           # Pydantic response models
│   │   └── models/            # SQLAlchemy models (planned)
│   ├── migrations/            # Alembic environment and versions
│   └── tests/                 # pytest suite
└── context file/              # Product and engineering context docs
```

Context documents:

- [Project overview](context%20file/project-overview.md)
- [PRD](context%20file/easierreview-prd.md)
- [Architecture](context%20file/architecture.md)
- [Progress tracker](context%20file/progress-tracker.md)
- [UI context](context%20file/ui-context.md)
- [Code standards](context%20file/code-standards.md)
- [AI workflow rules](context%20file/ai-workflow-rules.md)

## Local development

### Prerequisites

- Python 3.11 or newer
- PostgreSQL available locally, or a valid remote `DATABASE_URL`
- A Supabase project for Auth
- Node.js only if you want to run `node --check script.js` for the frontend JavaScript

### Install

```bash
python -m pip install -e ".[dev]"
```

Create a local `.env` from the template:

```bash
# macOS / Linux
cp .env.example .env

# Windows PowerShell
copy .env.example .env
```

`.env` is ignored by Git. Never commit real credentials.

Default local database URL:

```text
postgresql+psycopg://postgres:postgres@localhost:5432/easierreview
```

Set the public Supabase values in `frontend/js/config.js` for the browser, and the Supabase project values in `.env` for the API:

### Run the API

Render runs from inside `backend/`, so local development should use the same module path:

```bash
cd backend
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Then open:

```text
http://127.0.0.1:8000/api/health
```

Expected response:

```json
{"status":"ok","service":"easierreview-api"}
```

### Run checks

From the repository root:

```bash
python -m ruff check .
python -m pytest
node --check script.js
```

Current expected results:

- Ruff: all checks passed
- pytest: 8 passed
- `node --check`: no syntax errors

### Database migrations

Alembic is configured but no domain tables exist yet. When models are added:

```bash
cd backend
python -m alembic revision --autogenerate -m "describe change"
python -m alembic upgrade head
```

Schema changes must go through migrations.

## Configuration

| Variable | Purpose | Example |
| --- | --- | --- |
| `APP_NAME` | API service name in health output | `EasierReview API` |
| `ENVIRONMENT` | Runtime environment label | `development` or `production` |
| `DATABASE_URL` | SQLAlchemy database connection | `postgresql+psycopg://...` |
| `SUPABASE_URL` | Supabase project URL | `https://your-project.supabase.co` |
| `SUPABASE_AUDIENCE` | Expected access-token audience | `authenticated` |
| `SUPABASE_JWT_SECRET` | Optional legacy shared-secret fallback | only for projects not migrated to JWT signing keys |

Frontend public config (`frontend/js/config.js`):

| Variable | Purpose |
| --- | --- |
| `SUPABASE_URL` | Public Supabase project URL |
| `SUPABASE_PUBLISHABLE_KEY` | Public publishable key for the browser |
| `AUTH_CALLBACK_PATH` | Browser callback route (`/auth/callback`) |

`backend/app/config.py` automatically converts Render's `postgres://...` connection string into `postgresql+psycopg://...` and derives the Supabase JWKS and issuer URLs from `SUPABASE_URL` when they are not explicitly set.

Render injects `DATABASE_URL` from the managed Postgres database, so no real connection string is stored in the repository.

Frontend code must never contain secrets. The Supabase publishable key is public; a `service_role` key or JWT secret is not and must never be placed in the browser.

## API

### Implemented

```http
GET /api/health
GET /api/auth/me
```

`GET /api/auth/me` requires:

```http
Authorization: Bearer <supabase-access-token>
```

Response:

```json
{"id":"11111111-1111-4111-8111-111111111111","email":"owner@example.com"}
```

Health response:

```json
{"status":"ok","service":"easierreview-api"}
```

Auth endpoints (`/signup`, `/login`, password reset, email confirmation) are handled by Supabase Auth on the frontend. FastAPI verifies the Supabase access token and uses the token `sub` as the owner identity.

### Planned contracts

```http
GET  /api/business
POST /api/business
POST /api/links
POST /api/links/{id}/test
GET  /api/qr/{code}
GET  /api/dashboard
GET  /r/{code}
```

Error shape:

```json
{"error":{"code":"INVALID_TOKEN","message":"The access token is invalid or expired."}}
```

Routers should stay thin. Validation and business logic belong in services. Every authenticated endpoint must validate input, then check auth and ownership, then act.

## Data and security model

### Planned tables

| Table | Fields |
| --- | --- |
| `profiles` | id (Supabase user UUID), email, created_at |
| `businesses` | id, owner_id (Supabase user UUID), name, timezone |
| `links` | id, business_id, code, google_url, active |
| `scans` | id, link_id, created_at, source, visitor_hash, is_bot |
| `google_connections` | Later: business_id, encrypted refresh token, location id, status, last_synced_at |
| `reviews` | Later: business_id, google_review_id, rating, text, reviewer_name, timestamps |

Supabase Auth owns credentials and sessions. Render Postgres stores application data only.

QR images are generated on request, not stored.

### Auth rules

- Supabase Auth handles email/password signup, login, email confirmation, password reset, and session tokens.
- The frontend uses the Supabase publishable key only; no `service_role` key or JWT secret is exposed to the browser.
- FastAPI verifies the Supabase access token on protected endpoints (`Authorization: Bearer <access_token>`).
- The verified token `sub` is the owner identity for database records.
- One owner per business.
- Every business query is filtered by the signed-in owner.
- `/r/{code}` is public.
- State-changing requests should check the Origin header for CSRF protection.
- Redirect endpoints should be rate limited.

### Invariants

1. Never redirect to a host outside the Google allowlist.
2. Never count a scan as a review.
3. Never show review data that was not retrieved from an authorized source.
4. Never filter customers by sentiment before sending them to Google.
5. A scan-logging failure must not block the redirect.
6. Never store raw IP addresses or plain-text Google tokens.
7. Store timestamps in UTC; group dashboard periods by the business timezone, defaulting to `Asia/Kolkata`.

## Deployment

### Render

`render.yaml` defines:

- Managed Postgres database: `easierreview-db`
- Web service: `easierreview-api`
- Root Directory: `backend`
- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- Health check: `/api/health`
- `DATABASE_URL` injected from the database
- `ENVIRONMENT=production`
- `SUPABASE_URL` (set in Render dashboard)
- `SUPABASE_AUDIENCE=authenticated`

The database entry contains only `name` and `plan`. Render's Blueprint schema does not accept an `engine` field under `databases`.

### Netlify

`netlify.toml` defines:

```toml
[build]
  publish = "."

[[redirects]]
  from = "/api/*"
  to = "https://easierreview-api.onrender.com/api/:splat"
  status = 200
  force = true

[[redirects]]
  from = "/r/*"
  to = "https://easierreview-api.onrender.com/r/:splat"
  status = 200
  force = true
```

The site publishes the repo root because `index.html`, `styles.css`, `script.js`, `assets/`, and `fonts/` live there.

If the Render service URL ever changes, update both redirects in `netlify.toml`.

### Supabase Auth

Configure in Supabase Dashboard > Authentication > URL Configuration:

| Setting | Value |
| --- | --- |
| Site URL | `https://easierreview.netlify.app` |
| Redirect URLs | `http://localhost:3000/auth/callback` |
| Redirect URLs | `https://easierreview.netlify.app/auth/callback` |
| Redirect URLs | `https://**--easierreview.netlify.app/auth/callback` |

Email confirmation, magic links, and password reset links use these allow-listed callback URLs. Keep the publishable key in `frontend/js/config.js`; keep secrets server-side only.

## Roadmap

| Milestone | Scope | Current status |
| --- | --- | --- |
| M1 | Repo, FastAPI, Postgres config, Alembic, deploy health endpoint | Complete |
| M2A | Supabase Auth signup/login/callback, token verification, `/api/auth/me` | In progress |
| M2B | Razorpay trial + ₹99/month subscription, webhook verification | Planned |
| M2C | Temporary seeded demo account | Planned |
| M3 | Business profile model, API, form, ownership | Planned |
| M4 | Google review link validation and testing | Planned |
| M5 | QR generation, PNG/SVG download, printable page | Planned |
| M6 | `/r/{code}` direct redirect, scan logging, bot handling, dedup | Planned |
| M7 | Dashboard cards, chart, empty/loading/error states | Planned |
| M8 | Google OAuth, encrypted tokens, review sync, review UI | Blocked on API approval |
| M9 | Security pass, backups, privacy page, delete account, release | Planned |

V1 launches without M8. It sells scan tracking and simple setup, not review analytics that require Google API access.

## Confirmed decisions

- Live SaaS from launch; no waitlist and no email-only collection.
- Direct customer redirect: scan → log scan → 302 to Google.
- No EasierReview interstitial.
- No permanent free plan; first month free, then ₹99/month.
- Payment setup required at signup with Razorpay Subscriptions.
- `Try demo` creates a temporary isolated demo account with seeded data.
- Backend and database on Render; static frontend on Netlify.
- QR redirect domain is the Netlify subdomain for now; replace before production printing.
- Repository remote: <https://github.com/khanolkarsujal/EasierReview.git>.

## Open questions

- Is there a business that qualifies for Google API access and will allow use of its profile?
- Which permanent domain should replace the temporary Netlify subdomain before QR codes are printed?
- Is email confirmation enabled in Supabase for this project, and which SMTP sender should be used?
- Should Razorpay remain in test mode until the first paying pilot?
- Are Render free-tier services acceptable for production redirect latency?

## Development rules

- Small, single-purpose modules. Fix root causes.
- Secrets live in environment variables, never in Git or frontend code.
- Python: type hints everywhere, Pydantic models for input/output, thin routers.
- Frontend: semantic HTML, ES modules, one shared API helper.
- Insert user or Google text with `textContent`, never `innerHTML`.
- Use existing UI tokens; do not introduce hardcoded colors.
- API prefix is `/api`.
- Schema changes only through Alembic migrations.
- Keep scan data and review data clearly separate in the UI.
- Do not add testimonials, customer counts, or fake result metrics.

## License

No license has been selected yet. Add one before public distribution.
