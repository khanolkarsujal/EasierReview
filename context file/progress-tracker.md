# Progress Tracker

## Current Phase
- Unit 0 complete.
- Git bootstrap complete: repository initialized on `main` and pushed to `https://github.com/khanolkarsujal/EasierReview.git`.
- M1 Foundation is complete and deployed.
- Live frontend: `https://easierreview.netlify.app/`.
- Live API: `https://easierreview-api.onrender.com`.
- `/api/health` verified directly on Render and through the Netlify rewrite.
- Render API service uses **Root Directory = `backend`**; commands run from inside `backend/`.

## Current Goal
- Finish M2A Auth with Supabase: configure the Supabase project, set public keys, test email confirmation/callback, and add an authenticated dashboard stub.
- Keep the deployed M1 health check green while adding auth.

## Completed
- PRD, architecture, standards, workflow rules, overview, and UI context drafted.
- Root `README.md` added with live URLs, verified health output, architecture, local setup, deployment settings, roadmap, decisions, and development rules.
- Static landing page implemented at the repo root: `index.html`, `styles.css`, `script.js`, `netlify.toml`, `assets/logo.svg`, and `fonts/`.
- Fonts `Switzer-Variable.woff2` and `GeneralSans-Variable.woff2` are present and used by the landing page.
- Unit 0: live SaaS landing page with no waitlist:
  - Netlify Forms and browser-only storage removed.
  - CTAs: `Start free trial`, `Try live demo`, `Log in`, `Sign up`.
  - Buttons point to `/signup`, `/login`, and `/demo` (real pages come in later units).
  - Copy uses the confirmed direct flow: scan QR → tracked redirect → Google review page. No EasierReview interstitial and no auto-post claim.
  - Pricing: first month free, then ₹99/month, payment setup required, cancel anytime.
  - FAQ updated for direct redirect, no auto-posting, and ₹99/month.
  - Fixed encoding/placeholder characters and `cafés`.
  - Phone preview has four responsive screens with proper mobile/tablet/desktop sizing.
  - UTF-8 without BOM, balanced HTML/CSS, `node --check` passing.
- Git:
  - Local Git repo initialized on `main`.
  - Origin set to `https://github.com/khanolkarsujal/EasierReview.git`.
  - First commit pushed: `Unit 0: live SaaS landing page`.
  - `.gitignore` added for secrets, virtual environments, caches, and OS files.
- M1 Foundation:
  - `backend/` package with FastAPI app and `/api/health`.
  - Config via `pydantic-settings`, including Render `postgres://` URL normalization.
  - SQLAlchemy engine/session factory and declarative base.
  - Alembic setup with `backend/alembic.ini` and `backend/migrations/`.
  - Pydantic response schema for health output.
  - Thin router; health logic in a service module.
  - Shared frontend API helper at `frontend/js/api.js`.
  - `pyproject.toml`, `backend/requirements.txt`, `.env.example`, and `render.yaml`.
  - Render Blueprint database uses only `name` and `plan`; invalid `engine` field removed.
  - Netlify rewrites for `/api/*` and `/r/*` pointing at the planned Render service.
  - `python -m ruff check .` passes.
  - `python -m pytest` passes.
  - Local/deployed health endpoint returns `{"status":"ok","service":"easierreview-api"}`.
- M2A Supabase Auth (in progress):
  - Supabase Auth selected for auth (email/password); Render Postgres kept for app data.
  - `/login/`, `/signup/`, and `/auth/callback/` static pages added.
  - Frontend Supabase client uses publishable key only (`frontend/js/config.js`, `supabase.js`, `auth-forms.js`, `auth-callback.js`).
  - FastAPI verifies Supabase Bearer tokens and exposes `GET /api/auth/me`.
  - Stable JSON error shape added for auth failures.
  - Auth tests added (8 tests total passing).

## In Progress
- M2A Supabase Auth wiring: configure project keys and test end-to-end sign-in.

## Next Up
1. In Supabase Dashboard set Site URL to `https://easierreview.netlify.app` and add redirect URLs for `/auth/callback` (prod, localhost, Netlify previews).
2. Put Supabase publishable key/URL in `frontend/js/config.js` and set `SUPABASE_URL` in Render env vars.
3. Deploy and test signup, email confirmation, login, callback, and `GET /api/auth/me`.
4. Add a minimal authenticated dashboard stub and logout button.
5. Build `/demo` (temporary seeded demo account) after auth is confirmed.

## Open Questions
- Is there a business that qualifies for Google API access and will let us use its profile?
- Which domain should replace the temporary Netlify subdomain before any QR codes are printed?
- Email provider for password reset?
- Should Razorpay test mode be used until the first live paying pilot?
- Are Render free-tier services acceptable for production redirect latency?

## Decisions (confirmed by Morax)
- The product is live SaaS, not a waitlist. No waitlist or email-only collection.
- Customer flow is direct: scan QR → log scan → redirect to Google. No EasierReview page between the scan and Google.
- No permanent free plan. Pricing: first month free, then ₹99/month.
- Payment setup is required at signup using Razorpay Subscriptions.
- `Try demo` creates a temporary demo account with seeded data.
- Backend and database host: Render + managed Postgres.
- QR redirect domain: Netlify subdomain for now; replace before printing production QR codes.
- Repository remote: `https://github.com/khanolkarsujal/EasierReview.git`.

## Architecture Decisions
- Customers go straight to Google: reviews cannot be posted on their behalf.
- Tracked redirect is the default QR, so scans can be counted. Direct link stays available, untracked.
- V1 launches without Google API access.
- Billing states exist from M2 onward; demo accounts are exempt from billing.
- The static landing page stays at the repo root for now; `frontend/js/api.js` is the shared API helper.

## Session Notes
- Read `project-overview.md`, then `architecture.md`, then this file.
- M1 code is deployed; `/api/health` verified on Render and through Netlify. Root `README.md` documents the live setup.
