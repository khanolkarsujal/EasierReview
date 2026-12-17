# UI Context

## Theme
Light only. Warm off-white surfaces, near-black ink, one green accent, large rounded cards, soft shadows. Mobile-first from 360 px.

## Tokens
```css
@font-face{font-family:"Switzer";src:url("./fonts/Switzer-Variable.woff2") format("woff2");font-weight:100 900;font-style:normal;font-display:swap}
@font-face{font-family:"General Sans";src:url("./fonts/GeneralSans-Variable.woff2") format("woff2");font-weight:200 700;font-style:normal;font-display:swap}
:root{
  --bg:#ecebe7; --paper:#f6f5f1; --paper-raised:#fcfcfb; --paper-sunken:#efeeea; --paper-deep:#e8e7e2;
  --ink:#1a1a18; --ink-muted:#666662; --ink-faint:#8a8a84;
  --line:#ddddd8; --line-strong:#cfcfca;
  --accent:#9ee86f; --accent-soft:#dff3cf; --linkedin:#2d64bc;
  --radius-card:28px; --radius-pill:16px;
  --shadow-soft:0 1px 2px rgba(26,26,24,.04),0 8px 24px rgba(26,26,24,.03);
  --shadow-float:0 8px 24px rgba(26,26,24,.06),0 2px 6px rgba(26,26,24,.04);
  --font-body:"Switzer",ui-sans-serif,system-ui,-apple-system,sans-serif;
  --font-display:"General Sans",ui-sans-serif,system-ui,-apple-system,sans-serif;
  --transition:220ms cubic-bezier(.2,.8,.2,1);
  /* proposed additions */
  --error:#b42318; --success:#2f6b1f;
}
```

## Usage
- Display font for headings and big numbers; body font for everything else.
- Accent is a fill (with `--ink` text), never text on light surfaces.
- `--ink-faint` is for decoration only; it is too light for small text.
- `--linkedin` is unused in EasierReview; remove if nothing needs it.
- Cards use `--radius-card`; buttons and inputs use `--radius-pill`.

## Layout
- Top bar; single column on mobile.
- Dashboard: stat cards, scan chart, QR card.
- Every data view has loading, empty, error and success states.
- Visible keyboard focus; respect reduced motion; tap targets at least 44 px.
