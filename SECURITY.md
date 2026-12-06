# Security Policy

Apply Studio runs 100% client-side in your browser (`localStorage` + Web Workers / `pdf-lib`).

- Personal PII, private Google Drive links, and signature assets are strictly excluded from this public PWA build.
- Apps Script bridges enforce Draft-only creation (`DRAFT_ONLY_MODE = true`).
- Report security issues via GitHub Security Advisories on `oktafianbp/cover-letter-studio`.
