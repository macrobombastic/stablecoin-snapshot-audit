# Measured generation times

Measured on 2026-12-21 UTC on one Apple Silicon Mac with Python 3.11 and dependencies already installed. These observations measure draft-pack generation, not analyst interpretation, editing, presentation preparation or publication.

## Working-session measurements

Each of five runs started a fresh Python process and generated all twelve artifacts for the default ten assets. Operating-system and font caches were not cleared. Offline sample tests overlapped the beginning of the live series; these are working-session observations rather than isolated laboratory benchmarks.

| Series | Processes | Full-process wall time, median | Minimum–maximum | CLI generation timer, median |
| --- | --- | --- | --- | --- |
| Live, including source requests and exports | 5 | 0.991 s | 0.971–1.315 s | 0.918 s |
| Offline synthetic sample | 5 | 0.375 s | 0.364–0.403 s | 0.308 s |

The provider-reported credit counts across the live series were **1, 0, 0, 0, 0**. These are response metadata; no billing or caching behavior is inferred. The source receipt remains authoritative for the displayed run. Timing observations from this series used the working usability patch before its version metadata was advanced to v0.2.1.

A separate v0.2.1 filming execution, selected for its real human-readable receipt rather than speed, reported **1.392 s** on the CLI generation timer and **1.715715 s** for the full Python process. The provider reported one CoinMarketCap API credit. Its ten-asset, twelve-file output passed the artifact verifier. A rounded on-screen **1.4 s** refers to that execution's CLI generation timer, not installation or the full process.

Do not treat these small single-machine samples as a performance guarantee, quote the fastest run as typical, or infer hours saved. Live data and full execution receipts stay in ignored local output directories.

## Reproduce the measurement

After setup, run the free offline sample benchmark:

```bash
uv run --frozen python tools/measure_runs.py --runs 5 --output out/measurement-sample
```

With a configured key, `--mode live` measures actual source requests and can consume API credits. The tool permits one to five runs, preserves every receipt and stops on failure. Choose a new output directory each time. It records Python/platform information, wall time, the CLI timer and reported credits separately. Its default selected pack is the final successful run, independent of speed.

## Measuring an equivalent manual workflow

No manual-workflow comparison has been executed. To measure it, use a fixed synthetic dataset and the same output acceptance criteria on both sides:

1. Prepare an HTML brief, five editable slides, a source-labeled chart and reusable CSV/JSON for the same selected assets. Keep units, observation times, missing-value flags and rounding requirements identical.
2. Record setup separately. Start active-work and wall clocks when the prepared inputs become available; stop when the outputs pass the same content checks. Record interruptions explicitly.
3. Use a trained participant's normal tools and retain the actual deliverables. Repeat the task with the automated sample workflow, including equivalent inspection and corrections on both sides.
4. Record machine generation, human review and substantive research/interpretation separately. An automatically generated draft must not be compared with a fully authored research note.
5. Report observations and task scope before a speedup or time-savings claim. A timed agent exercise is not evidence of a bank analyst's typical working day.
