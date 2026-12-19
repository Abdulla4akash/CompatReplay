# CompatReplay 1.0.0

**An offline dataset and benchmark for replaying historical browser compatibility records at fixed browser versions.**

[Open the viewer](https://abdulla4akash.github.io/CompatReplay/) · [Download v1.0.0](https://github.com/Abdulla4akash/CompatReplay/releases/tag/v1.0.0) · [Data card](DATA-CARD.md) · [Rights and provenance](RIGHTS.md) · [Maintenance](MAINTENANCE.md)

## The problem

MDN [Browser Compatibility Data](https://github.com/mdn/browser-compat-data) (BCD) records the browser version in which each web feature first shipped. Comparing yearly snapshots of these records gives a count of the features that became usable in Chrome, Firefox and Safari together. Two things change between snapshots. Browsers release new versions, and contributors revise the records for old versions. A plain difference of two snapshots mixes the two.

CompatReplay separates them. For each feature and each pair of years it evaluates three answers: the earlier table at the earlier browser versions, the later table at the same earlier versions (the replay), and the later table at the later versions. A feature whose replay already shows joint support did not gain it from a browser release. The later table revised the record.

In the adjacent-year comparisons, 1,372 rows record a gain in joint support. The replay reproduces 230 of them (17%) at the earlier browser versions: 55 of 329 in the development split and 175 of 1,043 in the test split. `python evaluate.py check` prints these counts.

## Contents

- **A projected panel** of six June BCD vintages from 2021 to 2026, with 123,875 comparisons across 13,148 feature paths. Every label follows a deterministic rule.
- **A benchmark** with development and test splits by feature family, a reference scorer that rejects malformed submissions, and four reference predictors (carry, lookup, placebo and an oracle patch).
- **An offline viewer** in one HTML file with no server and no external assets.
- **A rebuild path** from the pinned upstream packages, verified by SHA-512. The rebuilt data directory is identical to the distributed one (`diff -qr data rebuilt`).

## Try it

Open the [viewer](https://abdulla4akash.github.io/CompatReplay/), or open **index.html** as a local file. Select 2021 and search for `css.properties.scroll-margin-inline`. Expand the key. BCD 3.3.9 records no Chrome support, while 5.1.3 gives Chrome 69. The 2021 target was already Chrome 91. Change the browser selection to Safari alone to see why the conjunction matters.

## Release and licences

The [v1.0.0 release](https://github.com/Abdulla4akash/CompatReplay/releases/tag/v1.0.0) contains the complete archive, checksums and source. All 123,875 comparisons across 13,148 feature paths are included. The data and documentation use [CC0 1.0](CC0-1.0.txt). The original software, including the viewer, uses the [MIT License](LICENSE-MIT.txt). See [rights and provenance](RIGHTS.md) for details.

## Quick start

Run from the extracted directory with Python 3.9+ (standard library). Source downloads are optional.

```sh
python test.py
python evaluate.py check
python evaluate.py export my-dev --split dev
python evaluate.py score my-dev/lookup.csv --split dev
```

The example scores 1,668 true positives, 255 misses, 5 false positives and 79,972 true negatives. Export creates a **new directory**. Use `--split test` with a different directory after fixing your method. Check regenerates labels and patches in temporary storage and checks the archive manifest if present. To regenerate the viewer run `python demo.py`. An optional UI smoke test uses Node 22 with `node test-viewer.js`.

## Three uses

1. **Trend reconstruction.** Keep exact path and both package versions with every statistic. Compare codes 011 and 001. Count each family once for the primary prevalence question, even if several keys change.
2. **Offline benchmark.** Given only questions.csv, reconstruct the as-recorded gains from one later table. Columns include both target triples and the later thresholds. Replace lookup.csv predictions. Preserve the header and exactly one row per key and year pair. The scorer rejects missing, duplicate and foreign rows. Report all four confusion counts, then precision and recall where defined. Test labels are open. Keep earlier records, patches and any information derived from test families out of predictors. This is a reproducible diagnostic, unsuitable for a secret leaderboard.
3. **Regression testing.** Compare an implementation with the old/replay/new masks in data/cases.csv. Try an intentionally wrong decimal comparison for 15.10 versus 15.9 on a fixture. Recover all adjacent subset gains from the later table plus the patch. This tests query semantics, without invoking any browser.

## Limitations

The panel keeps only simple records that survive in both years, which favours established and uncomplicated features. Mobile browsers and other browser families are absent. A record update can reflect an editorial decision, a schema change or delayed evidence, so this resource cannot date an implementation, infer real interoperability or rank vendors. Repeat queries are dependent, and feature families need not be statistically independent. The test labels are open, so the benchmark is a reproducible diagnostic and is unsuitable for a secret leaderboard. AI assisted the design, implementation, testing and writing. The [data card](DATA-CARD.md) gives the full list.

## Citation and documentation

Cite the [v1.0.0 release](https://github.com/Abdulla4akash/CompatReplay/releases/tag/v1.0.0) with [CITATION.cff](CITATION.cff). The release has no DOI and the work is not peer reviewed.

Read [DATA-CARD.md](DATA-CARD.md) for bits, cohorts, provenance and limitations, [RIGHTS.md](RIGHTS.md) for licences, and [MAINTENANCE.md](MAINTENANCE.md) for updates. No network request is made by the viewer or evaluation. Only fetch.py retrieves upstream inputs.

The data and code on `main` are identical to the v1.0.0 archive. This README and CITATION.cff were revised after the release, and SHA256SUMS records the revised README.
