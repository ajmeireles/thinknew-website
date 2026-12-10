# Recovery attempt 06 — external dependencies and consolidation

Date: 2026-12-10. Inspected 39 verified HTML files and recovered CSS. Historical dependencies identified:
- jQuery 1.12.4 (Google CDN, 38 HTML), 1.8.2 (38 HTML, HTTP/HTTPS variants), unversioned code.jquery.com/jquery.js (one launch capture).
- Bootstrap 3.3.5 CSS (launch), 3.3.7 CSS and JS (38 HTML).
- KineticJS 5.2.0 (launch).
- Pragmaticmates jquery.final-countdown.js (launch; exact version unverified; not assumed equivalent to other countdown packages).
- Font Awesome kit (25 HTML; version unknown).
- Google Fonts Raleway, Kaushan Script, Lato; exact historical font bytes not established.
- Analytics present in later captures; excluded from execution and recovery plan.

Sources checked: https://releases.jquery.com/jquery/ ; https://blog.getbootstrap.com/2015/06/15/bootstrap-3-3-5-released/ ; https://blog.getbootstrap.com/2016/07/25/bootstrap-3-3-7-released/ ; https://www.npmjs.com/package/kinetic . Fixed versions identifiable; byte identity with historical CDN responses not established. Direct curl download of jQuery failed DNS; web access to jQuery raw file and Wayback CDX failed. No external dependency bytes recovered this step.

Local recovery package delivered: 13 dependency targets, 6 pinned-version distribution fallback candidates and 2 bounded Wayback domain index queries. Archive replay targets can resolve to other times; authenticity requires verification. HTTPS verification retained, approved destinations, bounded responses, no JS execution, no analytics, no automatic Git writes. Python compilation, plausible/invalid response tests, local curl metadata format and ZIP CRC passed. Live network run pending; CSS font binary dependencies and licensing review pending.

Consolidated private archive prepared: all 39 corrected HTML verified again against SHA-256 and Arquivo.pt SHA-1 base32 digests; 53 non-font unique resources verified against local manifests; four font resources retained in owner's existing original asset ZIP with hash/path references; prior local navigable preview, inventories and SHA256SUMS. Original HTML/JS stored with additional .txt suffix to prevent accidental execution. No new visual fidelity claim. Raw network-injected files not included. ZIP CRC passed. Keep original owner archives. No original site contents published; no merge. P01 remains incomplete pending external recovery, fidelity/security/rights review and owner approval.
