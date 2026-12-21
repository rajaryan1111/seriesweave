# Deployment record and recovery

[Project](https://vercel.com/raj-aryans-projects-f2e9eead/seriesweave-ultimate) · [Deployment](https://vercel.com/raj-aryans-projects-f2e9eead/seriesweave-ultimate/GUEU8vj1sDUk9SGNGXfHsmMX3fBc) · [Public workbench](https://seriesweave-ultimate.vercel.app/)

## Release evidence

- The original local suite passed 143 tests. The private package manifest matched all 816 entries. These cover the supervised build. The new guest API has eight additional offline tests, including key rotation, a fresh interpreter, record tampering, holds and stale approval refusal.
- Production returned HTTP 200 for both forms of the API root, health, readiness, three frontend assets and valid guest requests. All frontend bytes matched local files. The first post-deploy check of the final build took 579 ms for the HTML, 498 ms for health, 578 ms for readiness and 343 ms for initial state from one network. No provider-confirmed cold-start trace or sustained-load claim.
- Chrome 159 verified a recorded rail case, charts, graph, agent trace, approval, export, context, refresh and a separate browser context. Tests traversed ten series with 44 rows, checked date exclusion, an unsupported question, the signed difference and two citations, download, theme, retrieval and history. An intentional 400 is expected. Browser-local interception of a 503 verified the error and retry path. Checked body width at 320, 375, 390, 768 and 1440 CSS pixels. Phone screenshots use a Chrome viewport.
- Safari on macOS loaded the rail case and official ABMI comparison with the same signed result and review control through its normal interface. Remote automation stayed disabled. This was a smoke check, not the entire Chrome suite.
- Lighthouse 13.9.1, final mobile run on the public URL, 2026-12-20 21:40 UTC. Performance 100, accessibility 100, best practices 100. First contentful paint 0.9 s, largest contentful paint 1.1 s, total blocking time 10 ms, layout shift 0. These are single-run lab results. Earlier runs varied. Manual accessibility conformance remains unassessed.
- Fixed an early Guide click while data was loading, restricted the default static resource origin and made both /api and /api/ discoverable. The API operates on bundled snapshots. During deployment, both ABS source references returned 200 to HEAD. The four original ONS CSV references returned 403 to automated requests, including GET. Their availability to other clients is unknown. Keep these historical citations intact and use the ONS release directories in the README. No remote refetch is required to calculate results. No new publisher data was imported.

## Security boundary

The public guest can explore only a fixed catalog. No uploads, SQL, filesystem paths from clients, arbitrary code, prompt execution, outbound tools or shared write endpoints. Official requests use an ASCII grammar and series allowlist. The API rejects duplicate keys, oversized bodies, unsupported methods, bad origins and invalid state. Browser rendering escapes variable text. CSP restricts network, scripts and styles to self and denies framing, form submission and base overrides. HTTPS, HSTS, nosniff, same-origin resource policy, referrer protection and explicit origin configuration are in use. Same-origin checks are browser protections, not user identity.

HMAC-SHA256 binds the readable snapshot to the demo key and recording pin. Untrusted bytes cannot update shared state. Serial requests reduce concurrent tab races. Earlier valid snapshots can be replayed or forked, and new preview actions supersede previous official previews. Use no personal data. API responses have private no-store semantics. The host may retain request metadata. Reset creates a fresh guest state. The service never accesses a personal workspace or model.

A warm process keeps at most 2,048 rate counters. Per client and bucket the limits are 90 API reads, 90 desk posts or eight unsupported methods in 60 seconds per instance. The ninth unsupported method returned 429. Instances can scale or restart, so this does not provide a distributed quota. The function deadline is 10 seconds. The browser gives up after 20 seconds. A lost response can require reloading the prior snapshot. Read-only startup validates the recording digest, and official computations check two more pins. No durable writes or shutdown flush are needed.

Prepublication checks included redacted Gitleaks on private Git history and the public tree, Ruff, Pyright, JavaScript syntax, and four targeted Semgrep rules for execution, network/database access and unsafe rendering. No findings in that scan scope. Guest errors were exercised over HTTPS with malformed and duplicate JSON, invalid session, oversized payload, foreign origin and unsupported method. Dependency review found no third-party runtime packages in this source. The temporary tool lock audit included optional paths with 15 moderate, 20 high and one critical advisory. The high/critical package paths were absent from disk, including tar. The non-optional audit reported zero. Neither tool nor its lock is deployed. This is a bounded review. Independent security clearance, confidential production use, resilience to distributed abuse and scientific validation remain outside scope.

## Cost and inference decision

[Hobby](https://vercel.com/docs/plans/hobby) was verified for this personal, noncommercial demonstration, subject to [terms](https://vercel.com/legal/terms). No paid service, database, dedicated domain or model API was activated. Incremental recurring cost ₹0. Published included quotas at review were four active CPU hours, 360 GB-hours provisioned memory and one million function calls, shared with other work on the account. Quota exhaustion may interrupt service. Check usage before a high-traffic event. No uptime guarantee.

[Vercel Functions](https://vercel.com/docs/functions/limitations) lists 2 GB and one vCPU on Hobby. The staged payload is 375,270 bytes before platform packaging. Keep the local Apache-2.0 Qwen2.5-Coder 1.5B Q4_K_M model and MIT llama.cpp runtime off the host. The original Mac path requires pinned local assets, isolated execution, one worker, three threads, 2,048 tokens, bounded output and 45 s response / 120 s investigation limits. A roughly 1 GB GGUF file would exceed the normal function bundle ceiling alone. A cold download or shared concurrent worker would lack the local process and resource safeguards. No hosted inference was attempted.

[Render free](https://render.com/docs/free) has a 15-minute idle spin-down and 750 workspace hours. Its [512 MB instance](https://render.com/pricing) cannot accommodate the current worker envelope. [Spaces CPU Basic](https://huggingface.co/docs/hub/spaces-overview) offers 16 GB and two vCPUs with nonpersistent disk and sleep. RAM alone cannot establish equivalent Mac loading constraints, cold-start behavior or concurrency isolation. A second service adds an unnecessary trust boundary for the arithmetic API.

## Owner redeployment and rollback

1. Verify the branch and runtime manifest from a clean checkout. Run the offline checks in the README. Verify the project still uses the personal Hobby tier and that production has a sensitive `DEMO_KEY` consisting of 32 random bytes encoded as 64 lowercase hex characters. Never print, commit or embed it. A key rotation invalidates all guest snapshots after redeployment.
2. With an already authorized Vercel CLI (tested 69.6.0), run these commands from the branch root. Only run the last line when a production publish is intended.

```sh
target="$(mktemp -d)/runtime"
python3 -B stage.py "$target"
cd "$target"
vercel deploy --prod --project seriesweave-ultimate --scope raj-aryans-projects-f2e9eead
```

3. Verify the production alias, API readiness, public asset hashes and browser flow. If the origin changes, update the exact site in vercel.json, tests and documentation and review the runtime pins before deployment. Do not connect the full development tree.
4. If checks fail, stop sharing the link. Restore the last verified deployment from the project dashboard if available, or check out the known-good public commit and redeploy its allowlisted files. Re-run smoke checks and reset expired tabs. If signing material was exposed, replace it and redeploy clean code with the new secret rather than rolling back to an old credential. Never import a guest snapshot into a trusted system.
