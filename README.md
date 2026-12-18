# CompatReplay 1.0.0

Offline research dataset for replaying historical browser compatibility records. Start with **index.html**. It works as a local file, without a server or external assets. Select 2021 and search for `css.properties.scroll-margin-inline`. Expand the key. BCD 3.3.9 records no Chrome support, while 5.1.3 gives Chrome 69. The 2021 target was already Chrome 91. Change the browser selection to Safari alone to see why the conjunction matters.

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

Read DATA-CARD.md for bits, cohorts, provenance and limitations, RIGHTS.md for licences, and MAINTENANCE.md for updates. No network request is made by the viewer or evaluation. Only fetch.py retrieves upstream inputs.
