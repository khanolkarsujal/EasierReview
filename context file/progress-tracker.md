# Progress Tracker

## Current Phase
- Unit 0 (landing page conversion) complete.
- M1 Foundation is **not complete**. The workspace still contains only the static landing site; no FastAPI backend, database, or migrations exist yet.

## Current Goal
- M1: initialize the repo structure, FastAPI health endpoint, Postgres connection, Alembic, tests, and deployment wiring.

## Completed
- PRD, architecture, standards, workflow rules, overview, and UI context drafted.
- Static landing page implemented with current files only: `index.html`, `styles.css`, `script.js`, `netlify.toml`, `assets/logo.svg`, and `fonts/`.
- Fonts `Switzer-Variable.woff2` and `GeneralSans-Variable.woff2` are present at the project root and used by the landing page.
- Unit 0: converted the landing page from waitlist mode to live SaaS mode:
  - Removed all waitlist/Netlify form markup and submission logic.
  - Replaced CTAs with `Start free trial`, `Try live demo`, `Log in`, and `Sign up`.
  - Buttons point to `/signup`, `/login`, and `/demo` (routes to be built in later units).
  - Rewrote copy to the confirmed direct flow: scan QR → tracked redirect → Google review page. No EasierReview interstitial and no auto-post claim.
  - Fixed broken/placeholder characters and `cafés` encoding.
  - Pricing now shows one paid plan: first month free, then ₹99/month, payment setup required, cancel anytime.
  - FAQ updated for direct redirect, no auto-posting, and the ₹99/month price.
  - Phone preview updated to four screens: link, QR, direct Google redirect, scan dashboard.
  - CSS updated for mobile nav/actions, hero CTAs, phone screens, and single pricing card.
  - UTF-8 without BOM, no replacement characters, balanced HTML/CSS, and `node --check` passing.

## In Progress
- None.

## Next Up
1. Initialize Git and create the target structure: `frontend/`, `backend/app/`, `backend/tests/`, `docs/`.
2. M1 Foundation: FastAPI `/api/health`, Postgres connection, Alembic setup, `pyproject.toml`, Ruff, pytest, `.env.example`.
3. Deploy backend to Render with managed Postgres; add Netlify rewrites for `/api/*` and `/r/*`.
4. Add the shared frontend API helper.

## Open Questions
- Is there a business that qualifies for Google API access and will let us use its profile?
- Which domain should replace the temporary Netlify subdomain before any QR codes are printed?
- Email provider for password reset?
- Should Razorpay test mode be used until the first live paying pilot?

## Decisions (confirmed by Morax)
- The product is live SaaS, not a waitlist. No waitlist or email-only collection.
- Customer flow is direct: scan QR → log scan → redirect to Google. No EasierReview page between the scan and Google.
- No permanent free plan. Pricing: first month free, then ₹99/month.
- Payment setup is required at signup using Razorpay Subscriptions.
- `Try demo` creates a temporary demo account with seeded data.
- Backend and database host: Render + managed Postgres.
- QR redirect domain: Netlify subdomain for now; replace before printing production QR codes.
- M1 Foundation is false and must be built from scratch.

## Architecture Decisions
- Customers go straight to Google: reviews cannot be posted on their behalf.
- Tracked redirect is the default QR, so scans can be counted. Direct link stays available, untracked.
- V1 launches without Google API access.
- Billing states exist from M2 onward; demo accounts are exempt from billing.

## Session Notes
- Read `project-overview.md`, then `architecture.md`, then this file.
- Do not resume from the old claim that M1 was complete. Start at M1 Foundation.
