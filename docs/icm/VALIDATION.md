# Executed local validation

Status: version 0.2.0, locally verified on 2026-12-20 UTC. The [machine-readable record](VALIDATION.json) identifies the source revision, exact receipts, selected IDs, measured runtimes and remaining limits. The [version 0.1 record](VALIDATION-v0.1.0.json) preserves the initial three-asset implementation checks.

## Current execution

- **37 offline product tests passed.** They cover identities/currencies, missing versus zero, exact decimals, fractional/future/naive timestamps, Treasury definitions/calendar/fallback, claim lineage, credential boundaries, retries, atomic output and cross-format values. New tests cover ten reviewed IDs, canonical case, selection order, duplicate/unknown inputs, offline catalog listing and full exports for 1, 4, 8 and 10 assets.
- **Ten-asset live collection passed:** one CoinMarketCap API quote request, one reported credit, twelve generated artifacts and no warning-level issues under the configured rules. Observed runtime was 1.398 seconds. Treasury context is fetched separately. Actual account plan and distribution rights are not inferred.
- **The quote credit rule was verified against the current official reference:** one credit per 250 returned assets in a single currency, rounded up. Runtime symbol selection resolves the packaged IDs locally; no map lookup is made per run.
- **Fixture runs remained below 30 seconds.** The ten-asset CLI smoke took 0.489 seconds with local caches; example generation measurements are in JSON. The older cold-font-cache and fresh-environment measurements remain in the version 0.1 record rather than being attributed to this build.

## Identity and presentation checks

Catalog identities were reviewed against the public map response using ID, name, symbol and slug. USDG, USD1, DAI, USDT and USDe had competing ticker matches; some inactive rows appeared despite the active-status filter. The reviewed IDs are explicit selections. Canonical spelling, selected identity/currency checks and user order are preserved throughout the pack. The catalog is not an automatically ranked top ten.

Chrome inspected baseline, monochrome and degraded ten-row local reports at desktop and mobile widths. Export links, page errors, remote requests and document overflow were checked; results are in JSON. The table can scroll inside its container on a small screen.

LibreOffice 26.8.3.1 rendered all five slides with ten table rows and ten chart categories visible. Signed negative values and the last asset's source information remained visible. The table, source panel and reference-price figure scale to the selected count. Programmatic tests inspect native chart data, table rows, selected order and footer boundaries. Essential source/date/mode notes remain visible; detailed field flags stay in the data/quality outputs and slide notes.

The earlier reader import/re-export retained native table/chart objects. Microsoft PowerPoint UI behavior and exact bank-specific rendering remain untested. LibreOffice is a separate local verification tool, not a runtime dependency.

## Repository, credentials and packaging

The macOS launchers are under scripts/ and return to the project root before running. The untested Windows .cmd launchers were removed. Both shell scripts pass syntax checks. The CLI remains the cross-platform entry point; Windows execution was not tested.

An isolated temporary Git repository verified that out/, dist/, .env and release archive types are ignored while source files, scripts and .env.example remain eligible. The actual project was not initialized, pushed or published. ZIP/wheel/source archives are local release candidates intended for GitHub Releases, separate from the source tree.

The supplied key remains in an ignored local .env with restricted permissions. Public examples and terminal recordings are independently synthetic. Provider payloads and keys are not included in public samples. Artifact fingerprints and CSV/JSON/native-chart consistency are verified separately. Current package/privacy checks are recorded in JSON.

## Product and publication boundaries

Transparency about demand belongs here and in methodology rather than the README opening: no target-user interview, recurring client reuse or measured time saving establishes market fit. Different stabilization mechanisms do not imply equivalent backing or risk; one current snapshot does not establish trends, reserves, solvency or causal effects.

New live generation requires Python setup and a suitable key. Actual bank deployment, Windows runtime, Microsoft PowerPoint UI, account plan and real-data distribution rights remain unverified. No paid third-party service, external publication, automatic posting or remote GitHub CI execution occurred.

## Pre-publication documentation check — 2026-12-21 UTC

After the sole-author metadata update and repository-presentation review, the 37 product tests and 13 workspace tests passed again. A new ten-asset fixture produced twelve artifacts in 0.389 seconds, with matching manifest fingerprints, CSV/JSON quantities and native chart values. The code/source fingerprint and current public examples are recorded separately in [repository review checks](REPOSITORY_REVIEW.json); the earlier live receipt above remains tied to its original source revision and is not described as a new live request.

Static previews were captured from the current synthetic report/figure and the baseline PPTX rendered through LibreOffice. The 1280 × 640 social preview is below 1 MB. Original layout sources and input/output fingerprints are retained under docs/assets/. No product video was rendered. GitHub account authorization, remote CI, repository creation and social-preview upload are separate from these local checks.


## Usability patch validation — 2026-12-21 UTC

The terminal-aware receipt, explicit --json/--human, --sample alias and clean native axis ticks pass 41 offline tests. All three regenerated synthetic packs and the separate live filming pack pass manifest, exact CSV/JSON and native-chart consistency checks. LibreOffice renderings of baseline, partial and live chart slides contain no raw long-decimal ticks; signed bars, missing gaps and true zero remain distinct. A separate read-only visual review confirmed these observations. Full-slide readability is not proof of phone-scale film readability.

[Generation measurements](../MEASUREMENTS.md) distinguish five live processes, five samples and the separate filming run. There is no measured manual-workflow baseline or customer time-savings claim.
