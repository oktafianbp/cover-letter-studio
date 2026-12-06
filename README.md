<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img alt="Apply Studio PWA" src="assets/header-light.svg" width="880">
</picture>

# Apply Studio (Zero-Quota Jobseeker Command Center)

Offline-first iPhone PWA & Desktop suite built with zero AI token usage, zero custom domains, and zero paid servers.

## Key Modules
- **Dual-Track Portfolio Integration (`?track=power` & `?track=systems`):** Auto-selects the matching Oktafian portfolio track URL from JD keyword analysis.
- **Direct 21+ ATS JSON Radar (`ats_radar.py` + GitHub Actions):** Updates `radar_feed.json` every 6 hours with curated Indonesia, APAC, and Remote roles.
- **1:1 Canonical Cover Letters + Native Vector PDF 1.4:** Exact fidelity to `cover_letter_en.html` and `sl_formal.html`, plus `.docx` & `.eml`.
- **ATS Keyword Gap & Hard Blocker Analyzer:** Highlights matched credentials (ETS TOEFL ITP 590 CEFR B2 / Listening C1, BAN-PT Unggul & IABEE Washington Accord), clickable missing-keyword bullets, and experience/relocation dealbreakers.
- **PDF Merger & Target-Size Compressor (`pdf-lib` + Adaptive Compression):** Merge Cover Letter + Drive files + local scans and compress to fit `1 / 2 / 3 / 5 / 10 MB` upload caps.
- **Command Palette (`Ctrl+K`) & Light/Dark Telemetry Mode:** Accessible W3C DTCG Emerald-Teal tokens (`tokens.css`) across desktop and iOS Safari.

## C4 Architecture & 7 Reproducible Colab Labs

![Apply Studio C4 Architecture](docs/c4_architecture.svg)

- [Colab 07: OKLCH & APCA Security Lab](https://colab.research.google.com/github/oktafianbp/cover-letter-studio/blob/main/notebooks/07_oklch_apca_tokens_and_security_lab.ipynb)
- Full 7-notebook engineering suite indexed at [oktafianbp.github.io](https://oktafianbp.github.io/)
