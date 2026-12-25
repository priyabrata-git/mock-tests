# Architecture

- **Front end:** one self-contained HTML file (markup, styles, app logic and
  test data embedded), so it loads fast, installs as a PWA and works offline
  via a service worker.
- **Accounts & sync:** username + PIN login; attempts, to-dos and revision
  state sync through a small serverless backend (Google Apps Script over a
  Google Sheet). PINs are stored server-side as salted hashes — never in the
  front end.
- **Content pipeline:** each class becomes structured JSON (sets, directions,
  questions, options, keys, video timestamps); Python scripts patch the
  single-file build and a short-link registry gives every test a
  `priyabrata.fun/t/<code>` link.
- **Revision engine:** every few days the app assembles a revision test from
  all tough questions — wrong, skipped, marked, unattempted and slower than
  the teacher's own per-question pace — hardest first.
