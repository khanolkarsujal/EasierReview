# Code Standards

## General
- Small single-purpose modules. Fix root causes.
- Secrets live in environment variables, never in Git or frontend code.

## Python and FastAPI
- Type hints everywhere; Pydantic models for all input and output.
- Routers stay thin; logic goes in services.
- Lint and format with Ruff; test with pytest.

## HTML, CSS, JavaScript
- Semantic HTML; ES modules; one shared API helper.
- Insert user or Google text with `textContent`, never `innerHTML`.
- Use tokens from `ui-context.md`; no new hardcoded colors.

## API
- Prefix `/api`. Validate input, then check auth and ownership, then act.
- Errors: `{"error": {"code": "INVALID_REVIEW_LINK", "message": "..."}}`
- State-changing requests check the Origin header (CSRF).
- Rate limit login, signup and redirect.

## Data
- Store timestamps in UTC; group "today/week/month" in the business timezone (default Asia/Kolkata).
- Schema changes only through migrations.

## File Organization
- `frontend/` — pages, `css/`, `js/`, `fonts/`
- `backend/app/` — routers, services, models
- `backend/tests/` — automated tests
- `docs/` — these context files
