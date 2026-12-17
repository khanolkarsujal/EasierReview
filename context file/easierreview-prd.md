# EasierReview — Implementation PRD (V1)

Labels: **[Verified]** = in Google's documentation (checked 17 Dec 2026). **[Validate]** = assumption to test.

## 1. Product Overview
A QR tool that sends customers to a business's official Google review page and shows the owner how often it is used.

**Biggest risk: [Verified]** Google already gives businesses a free review link and QR code. EasierReview must sell what that lacks: scan tracking, a simple dashboard, and later review trends. **[Validate]** owners will pay for this.

### Confirmed product decisions (18 Dec 2026)
- Live SaaS from launch: no waitlist and no email-only collection.
- Customer flow is a direct redirect to Google: scan → log scan → 302 to Google. No EasierReview interstitial.
- No permanent free plan. Price is first month free, then ₹99/month.
- Payment setup is required at signup using Razorpay Subscriptions.
- `Try demo` creates a temporary, isolated demo account with seeded data.
- Hosting: FastAPI + Postgres on Render; static frontend on Netlify.
- QR redirect domain: Netlify subdomain for now; replace before printing production QR codes.

## 2. Goals and Non-Goals
Goals: setup under 3 minutes; one scan to Google; honest metrics; 5 pilot businesses.
Non-goals: posting reviews for customers, rating filters or gating, incentives, naming who scanned, proving a scan became a review, measuring profit from reviews, AI replies, CRM, automation.

## 3. Personas
- **Owner:** limited technical skill, wants quick setup and proof of value.
- **Customer:** no account, fast, free to post any honest rating.

## 4. User Journeys
- Owner: sign up → add business → paste link → test → download QR → view scans.
- Customer: scan → Google review page → (Google sign-in if needed) → write → submit.

## 5. Functional Requirements
| ID | Requirement | Test |
|---|---|---|
| F1 | Sign up, log in, log out, reset password | API tests; expired and reused reset tokens fail |
| F2 | Create and edit business name and timezone | Save and reload |
| F3 | Accept only HTTPS Google review links from an allowlist (g.page, search.google.com, maps.app.goo.gl, google.com) | Valid, typo, look-alike domain and `javascript:` cases |
| F4 | "Test link" button; owner confirms it opens their business | Manual; validation cannot prove ownership |
| F5 | Generate tracked QR; download PNG (at least 1000 px) and SVG | Scan both on Android and iPhone |
| F6 | Copy tracked link and direct Google link | Paste both |
| F7 | Printable A6 design with QR and neutral wording | Print and scan from 30 cm |
| F8 | Owner can change the Google URL without reprinting | Old QR opens new URL |
| F9 | Scans for today, 7 days, this month, plus daily chart; split by `qr`/`link` | Seeded data across day boundaries |
| F10 | Raw and unique scans (same visitor within 30 minutes counts once); known bots excluded | Repeat and bot user-agent tests |
| F11 | Delete account and its data | Rows removed; QR shows "inactive" page |

A "review-link click" is the `link` source above; it is not a separate event from a redirect.

### After API approval
| ID | Requirement | Test |
|---|---|---|
| G1 | Connect and disconnect Google by OAuth 2.0 | Consent, denial, revoked token |
| G2 | Sync rating, text, public name, timestamps | Compare 20 reviews with Google |
| G3 | Total, average, today/7 days/month, chart | Fixtures with edited and deleted reviews |
| G4 | Show "last synced" and clear errors | Force a 401 and a 429 |

## 6. Non-Functional Requirements
| ID | Target | How to test |
|---|---|---|
| N1 | QR generation under 1 s, p95, warm server | 100 requests, server timing |
| N2 | Dashboard usable under 2 s, p75, mid-range phone on 4G | Lighthouse throttled, seeded 10,000 scans |
| N3 | Redirect response under 500 ms p95, excluding Google; test from India | Load test 500 requests |
| N4 | Works at 360, 768 and 1280 px | Browser and real phone checks |
| N5 | Argon2id, secure cookies, rate limits, HTTPS | Security tests |
| N6 | No cross-business access | Two-account tests on every endpoint |
| N7 | Invalid links show a specific, fixable message | F3 cases |
| N8 | Loading, empty, error states for all data | Slow and failed network in DevTools |
| N9 | Review sync runs in the background, never blocking page load | Slow mocked Google API |
| N10 | Daily database backup; one restore rehearsed | Restore into a test database |

N1–N3 will likely fail on a host that sleeps when idle. Budget for an always-on backend or record the miss. No uptime, speed or freshness promise covers Google's services.

## 7. User Stories and Acceptance Criteria
| Story | Accepted when |
|---|---|
| As an owner, I want a QR so customers reach my review page | F3–F5 pass |
| As an owner, I want to print and display it | F7 passes |
| As an owner, I want to see scans by day, week and month | F9–F10 match test scans |
| As an owner, I want to see new reviews | G1–G3 pass; before that, shows "Not connected", never zeros |
| As a customer, I want to reach Google quickly | One redirect, no interstitial, no rating question |

## 8. Technical Architecture
See `architecture.md`: Netlify static frontend → FastAPI on Render → managed PostgreSQL on Render. Redirects use `/r/{code}?s=qr` on the Netlify subdomain until a permanent domain is chosen.

### Google facts
- **[Verified]** The Reviews API lists reviews (up to 50 per page) for verified locations, using OAuth scope `business.manage`.
- **[Verified]** A project with 0 quota has not been approved and must request Business Profile API access.
- **[Verified by secondary sources quoting Google]** Applicants need a profile verified and active for 60+ days with a website.
- **[Validate]** Approval time (reported up to 14 days), and whether your use case is approved.
- **[Validate]** OAuth app verification for public users. Apps left in testing mode typically need re-login every 7 days.
- **[Validate]** Google's limits on how long API review data may be stored. Read the policy before M8.

## 9. Milestones and Hours
Coding hours for a beginner-to-intermediate solo developer. Research and waiting are separate. These are estimates.

| Milestone | Tasks | Deliverable | Depends on | Code h | Research h | Done when |
|---|---|---|---|---|---|---|
| M1 Setup | Repo, FastAPI, Postgres, migrations, deploy hello-world | Running skeleton | — | 10 | 4 | Frontend calls deployed API |
| M2 Auth | Signup, login, sessions, reset, rate limits | Working accounts | M1 | 22 | 6 | F1, N5 pass |
| M3 Business | Model, API, form, ownership | Business page | M2 | 8 | 1 | F2, N6 pass |
| M4 Links | Validator, test button, errors | Saved valid link | M3 | 6 | 3 | F3–F4 pass |
| M5 QR | Generate, download, print view | Printable QR | M4, domain | 10 | 2 | F5–F7 pass |
| M6 Tracking | Redirect, logging, bots, dedup | Counted scans | M4 | 14 | 3 | F8, F10, N3 pass |
| M7 Dashboard | Queries, cards, chart, states | Scan dashboard | M6 | 20 | 3 | F9, N2, N8 pass |
| M8 Google | OAuth, token encryption, sync, review UI | Review analytics | API approval | 30 | 10 | G1–G4, N9 pass |
| M9 Release | Tests, security, backups, privacy page, delete account | Live product | M1–M7 | 24 | 4 | Checklist complete |

V1 (without M8): about **114 coding + 26 research hours**, roughly 9–12 weeks at 12–15 hours a week. M8 adds about **40 hours**, plus approval wait. Submit the access request as soon as you qualify.

## 10. Risks and Alternatives
| Risk | Level | Alternative / mitigation |
|---|---|---|
| API access refused or delayed | High | Ship scan-only; owner may type total and rating, labelled "entered by you" |
| Cannot retrieve individual reviews | High | Link to the owner's Google reviews page; use mock data to build M8 |
| OAuth setup and verification | High | Email/password login stays separate; pilot with approved test users |
| Free Google QR makes product unnecessary | High | Interview and pilot 5 owners before M8 |
| Redirect host fails or domain changes, breaking printed QRs | High | Own the domain, always-on host, monitoring; direct link as backup print |
| Quotas and sync errors | Medium | Sync a few times a day, back off on errors, show last synced |
| Inaccurate scan counts (bots, previews, repeat scans) | Medium | F10; call them "scans", not customers |
| Data privacy (including India's DPDP rules, **[Validate]** duties) | Medium | Collect little, privacy notice, deletion |
| Security: open redirect, account takeover | Medium | Allowlist, rate limits, ownership tests |
| Hosting cost | Medium | One small backend and database; set a monthly ceiling |
| QR image generation | Low | Standard library, no external service |

## 11. Success Metrics
- Businesses registered; percent that download a QR (target 80% in pilot).
- Scans per business per week; monthly active businesses.
- New reviews per business (from API, or owner-reported and labelled).
- Paid pilots (target 2 of 5), retention after 60 days, monthly recurring revenue.

## 12. Scope Priority
- **Must build now:** F1–F11, N1–N8, N10.
- **Live release:** Razorpay Subscriptions with first month free, then ₹99/month; payment setup required at signup.
- **After first users:** G1–G4 (request access early).
- **Only if requested:** multiple locations, staff accounts, custom print designs, email reports, exports.

## 13. MVP Launch Checklist
- [ ] Redirect domain owned and HTTPS working
- [ ] Printed QR scanned on Android and iPhone
- [ ] Two-account isolation tests pass
- [ ] Password reset works
- [ ] Backup restored once
- [ ] Error monitoring on
- [ ] Privacy notice and account deletion live
- [ ] Print wording asks for honest feedback, with no rating request or reward
- [ ] Unconnected review metrics say "Not connected"
