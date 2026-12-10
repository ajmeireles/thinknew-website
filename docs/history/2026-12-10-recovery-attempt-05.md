# Recovery attempt 05 — targeted retry

Date: 2026-12-10. Source: owner-supplied thinknew-assets-v2.zip and comparison with thinknew-assets.zip.

ZIP CRC passed. Recalculated SHA-256 for all six downloaded files and both JSON indices; all match manifest. Five PNGs decoded with Pillow (96x96, 120x120, 152x152, 57x57, 76x76). Recovered tn-navbar.css is readable CSS. Of six files, five match previously obtained bytes, and favicon-96x96.png is new. Cumulative 57 unique downloaded resources (previously 56); 91 of 93 active local resource requests succeeded across the three representative captures (97.8%). Twenty comment-only CSS references deferred. These are counts of requests, not total website coverage.

Two outstanding requests:
- assets/css/app.css: replay rejected by downloader as empty or oversized. Index has one HTTP 200 record at 20170222145651 with declared digest 3I42H3S6NNFQ2MSVX7XZKYAYSCX5QBYJ. Independently computed SHA-1 base32 of zero bytes equals declared digest. Strong evidence archived payload was empty; no actual bytes independently retrieved in retry. Can use an explicitly labelled empty placeholder for reconstruction.
- themes/thinkInvoice/favicomatic/apple-touch-icon-144x144.png: all nine records in received index report HTTP 404. Four replay attempts failed with 404. Not recovered; no need to repeat same requests. An alternative icon in reconstruction must be labelled as substitute, not original.

Resource hashes validated against local manifest, not independently against archival digests (except comparison of declared empty-file digest to computed empty-byte digest). Replay timestamps and host variants differ from requested homepage timestamps. No historical assets published to public GitHub; owner retains local archives. No merge. Next: inventory external dependencies, assess licensing and security, prepare consolidated local preservation and fidelity tests. P01 remains incomplete.
