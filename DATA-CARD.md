# Dataset card | CompatReplay 1.0.0

## Scope and provenance
MDN contributors publish [Browser Compatibility Data](https://github.com/mdn/browser-compat-data) under CC0 1.0. On 17 December 2026 the npm registry metadata for @mdn/browser-compat-data supplied publication times and SHA-512 integrity values. The last non-prerelease June package for each year 2021–26 is pinned in inputs.json. fetch.py verifies the six tarballs and reads only data.json and LICENSE. No sites or people were sampled. No upstream text notes, contributor details, software packages or full upstream records are included. Data are a derived projection of version facts and feature keys with automatically computed labels.

## Files
All CSV files are UTF-8 with headers. Preserve strings, leading zeros and dotted versions. Empty combinations in JSON counts mean zero. Rows in the archive are deterministic.

- data/targets.csv maps vintage indices 0 through 5 to packages and the unique release marked current for each desktop browser. These may lag actual releases. The fixed bit order throughout is Chrome (4), Firefox (2), Safari (1).
- data/coverage.csv counts all compatibility nodes (keys) in api, css, html, javascript and svg, then those qualifying as simple, by package and split.
- data/panel.csv has 63,818 unique (key,vintage) rows for 16,450 exact dot paths. A simple row has one object per browser with only version_added and optional notes. No arrays, partial implementations, flags, removals, nulls or unknown booleans. A dash encodes false. A version gives the inclusive start. A ≤ prefix guarantees support at and above that bound and leaves earlier versions unknown. Compare integer components padded with zeros. notes=1 flags any notes. standard=1 denotes standard track and no deprecation in that table. Notes are not interpreted.
- data/cases.csv has 123,875 unique (key,i,j) pairs with i<j across 13,148 keys and 2,189 families. Require panel records at both ends and determinate values in all nine cells. The old, replay and new bit strings evaluate (table i, targets i), (j,i) and (j,j). code is the three results of AND across browsers in that order. E.g. 011 is a recorded gain reproduced without moving targets. 001 needs target advancement in the later table, 101 is a gain invented by within-table differencing, 100 a recorded loss. 000 and 111 have stable joint answers. clean=1 requires both standard flags and neither notes nor ranges. balanced=1 requires simple records at all six dates. These are separate filters.
- family is the first two path components for api, first three otherwise, or the whole path if shorter. split=dev if the first byte of SHA-256 on UTF-8 vintage1/ followed by family is below 64, test otherwise. Repeat queries are dependent. Families approximate grouping and need not be statistically independent.
- data/dev.json and data/test.json give group summaries. primary uses adjacent years. affected counts distinct families with 011, gaining with 011 or 001, largest is maximum 011 row count from one family. by_date is adjacent in chronological order. by_gap is indexed by gap minus one. all covers all gaps. benchmark scores seven queries per adjacent row across 11,700 dev and 35,266 test rows. carry always predicts no gain. lookup differences the later table. placebo inspects the same number of rows as patches within each year pair, choosing nonempty new masks ordered by SHA-256 of placebo1/ plus key. It uses old answers there. patch is an oracle encoding with access to both inputs.
- data/{dev,test}-patch.csv are sparse exceptions for adjacent questions only. Default 000. XOR the replay mask with xor before querying gain. For an arbitrary nonempty browser set, gain requires all selected bits in new and at least one absent in old. Only disagreements on bits present in new can affect this predicate. Each is required by the singleton query. masked_out counts changed masks with no required flip. The patch cannot recover arbitrary old status.
- data/identity.csv lists clean adjacent rows with equal nonempty mdn_url in both packages. This post-confirmation restriction tests sensitivity to apparent documentation identity. URLs themselves are omitted.
- Predictions are seven binary digits ordered by mask integer 1,…,7 (S, F, FS, C, CS, CF, CFS). Each is one iff joint support changes from no to yes. Export includes only later thresholds plus both target triples and IDs, for adjacent pairs.

## Rebuild
The distributed panel is sufficient for all benchmark scores. Optional upstream replay requires internet and about 110 MB additional scratch. Use fresh paths.

```sh
python fetch.py source
python build.py source all rebuilt
python replay.py rebuilt
python score.py rebuilt dev
python score.py rebuilt test
python identity.py source rebuilt
diff -qr data rebuilt
```

## Limitations
A path can change meaning. The changing set of simple, surviving records favours established, uncomplicated features. Detailed caveats, mobile products and many browser families are absent. An update could reflect an editorial decision, schema change or delayed evidence. This resource cannot date implementation, infer actual interoperability, identify the reason for an edit, measure site breakage or justify a vendor ranking. It is neither the WebDX Baseline definition nor a browser test suite. AI assisted design, implementation, testing and writing. Labels follow deterministic rules. No human annotation or institutional ethics assessment.
The optional command `python retrospective.py` compares the next table and the fixed 2026 table on the same held-out paths with all five determinate adjacent and final lookups. Each printed row reports the eligible count, recorded gains and false negatives (miss) and positives (false) for each reconstruction. This analysis was added after the primary evaluation.
