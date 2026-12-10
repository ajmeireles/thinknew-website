# Recovery attempt 02 — 2026-12-10

Owner terminal excerpt: V2 failed on captures 20231019102417, 20230723034441 and 20230417000219 with `not enough values to unpack (expected 3, got 1)`. Full run not received; no successful retrieval established.

Root cause confirmed by inspecting V2 ZIP source and Python AST: curl write-out emits newline characters, but the Python split delimiter was a literal backslash followed by n. V3 uses splitlines(), checks exactly three fields and emits a diagnostic on malformed metadata. TLS verification remains enabled; output directory is separate.

V3 validation performed: Python compilation, mocked successful fetch, malformed metadata test, actual local curl write-out format test using file URI (not network), ZIP CRC. All passed. Real HTTPS retrieval and macOS execution remain unverified. V3 ZIP provided to owner. No website bytes recovered or committed in this step. No merge.
