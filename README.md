<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img alt="Apply Studio PWA" src="assets/header-light.svg" width="880">
</picture>

# Apply Studio (Personal Jobseeker Command Center PWA)

> **Scope Separation:** This repository hosts Oktafian's **personal job-search & cover-letter automation PWA** (`oktafianbp.github.io/cover-letter-studio/`). For **Recruiters & Hiring Managers** evaluating Oktafian's engineering portfolio, case studies, and 9 Colab labs, visit the dedicated public portfolio at **[https://oktafianbp.github.io/](https://oktafianbp.github.io/)**.

Offline-first iPhone PWA & Desktop suite built with zero AI token usage, zero custom domains, and zero paid servers.

## Key Modules
- **Dual-Track Portfolio Integration (`?track=power` & `?track=systems`):** Auto-selects the matching Oktafian portfolio track URL from JD keyword analysis.
- **Direct 21+ ATS JSON Radar (`ats_radar.py` + GitHub Actions):** Updates `radar_feed.json` every 6 hours with curated Indonesia, APAC, and Remote roles.
- **1:1 Canonical Cover Letters + Native Vector PDF 1.4:** Exact fidelity to `cover_letter_en.html` and `sl_formal.html`, plus `.docx` & `.eml`.
- **ATS Keyword Gap & Hard Blocker Analyzer:** Highlights matched credentials (ETS TOEFL ITP 590 CEFR B2 / Listening C1, BAN-PT Unggul & IABEE Washington Accord), clickable missing-keyword bullets, and experience/relocation dealbreakers.
- **PDF Merger & Target-Size Compressor (`pdf-lib` + Adaptive Compression):** Merge Cover Letter + Drive files + local scans and compress to fit `1 / 2 / 3 / 5 / 10 MB` upload caps.
- **Command Palette (`Ctrl+K`) & Light/Dark Telemetry Mode:** Accessible W3C DTCG Emerald-Teal tokens (`tokens.css`) across desktop and iOS Safari.
