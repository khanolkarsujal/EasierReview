# EasierReview

## Overview
EasierReview helps local businesses (salons, clinics, restaurants, workshops, home services) get genuine Google reviews with less friction. The owner pastes their Google review link and gets a QR code. Customers scan it and land on Google's own review page. The owner sees scan activity, and review data only if Google API access is approved.

## Goals
1. An owner goes from sign-up to a downloaded QR code in under 3 minutes (measure with 5 test owners).
2. A customer reaches Google's review page with one scan and no EasierReview account or page.
3. Scans are counted and never presented as reviews.
4. Test willingness to pay with 5 pilot businesses.

## Core User Flow
1. Owner signs up and adds business name.
2. Owner pastes the Google review link and tests it.
3. Owner downloads the QR code and prints it.
4. Customer scans, EasierReview records the scan and redirects.
5. Customer writes a review on Google.
6. Owner checks the dashboard.

## Scope
### In Scope (V1)
Auth, business profile, link validation, tracked QR, PNG/SVG download, copy link, printable page, scan dashboard.

### Later
Google Business Profile integration (needs API approval).

### Out of Scope
Posting reviews for customers, review gating, incentives, AI replies, CRM, marketing automation, revenue or profit attribution.

## Success Criteria
1. A scanned QR opens the owner's review page on Android and iPhone.
2. Owner A cannot read or change Owner B's data.
3. Dashboard scan counts match the test scans performed.

Full requirements: `easierreview-prd.md`.
