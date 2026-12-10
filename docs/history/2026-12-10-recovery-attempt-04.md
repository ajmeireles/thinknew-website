# Recovery attempt 04 — visual reconstruction

Date: 2026-12-10. Source: owner-supplied thinknew-assets.zip.
ZIP CRC passed. Manifest: 113 requests, 85 successful (75.2%), 28 failed (21 HTTP 404, 6 HTTP 503, 1 empty or oversized). All 85 successful entries match their local SHA-256 values; 56 unique files: 36 PNG, 1 JPG, 12 CSS, 3 JS, 4 font resources (EOT, WOFF, TTF, SVG). Original archive digests for assets not independently verified. Replay timestamps may differ from homepage timestamps.

Three representative captures: 20170222145405 (16 successful/2 failed); 20170807085645 (31/15); 20231019102417 (38/11). Recovered logos and slide imagery for all sections of the two institutional versions. Some failed requests are commented-out CSS references; not all are necessary for the homepage.

Local standalone HTML reconstruction delivered privately to owner. Uses extracted historical text, recovered images re-encoded as PNG, selected historical CSS with URL references removed, responsive layout adaptations, newly implemented keyboard/arrow/dot navigation. No legacy JS, analytics or remote dependencies. Countdown reconstructed from archived target and capture date, not original animation. External fonts and original slit transitions not reproduced. Historical product claims not current validation.

Tests in Chromium via page.set_content: 9 sections in 2023, next arrow and final dot navigate correctly; 6 sections in August 2017; 4 countdown units in February 2017; no page errors or external HTTP(S) requests observed. Initial file:// navigation blocked by environment policy, so opening the downloaded file on owner's Mac not independently tested. Desktop screenshot inspected. No original site or reconstruction published in public repository pending owner's review and rights/security assessment. No merge. P01 visual reconstruction preliminary, not complete archival recovery.
