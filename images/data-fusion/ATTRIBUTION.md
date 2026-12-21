# Data fusion figures

Derived from [Sen1Floods11 v1.1](https://github.com/cloudtostreet/Sen1Floods11), Cloud to Street, Derrick Bonafilia, Beth Tellman, Tyler Anderson and Erica Issenberg (2020). Contains modified Copernicus Sentinel data (2016–2019). The [imagery](https://storage.googleapis.com/sen1floods11/v1.1/catalog/sen1floods11_hand_labeled_source/collection.json) and [label](https://storage.googleapis.com/sen1floods11/v1.1/catalog/sen1floods11_hand_labeled_label/collection.json) STAC collections list proprietary terms. The course does not redistribute the source chips or hand labels. The [notebook](../../notebooks/data-fusion.ipynb) retrieves them directly for local use.

- paths.svg is an original schematic. Green highlights the operation combining modalities.
- fusion-bands.png plots aggregate channel distributions sampled before clipping.
- fusion-events.png shows full-chip per-event IoU and the difference from the stronger single-sensor U-Net in each row.
- fusion-loss.png shows pooled standard-test IoU for each level of simulated optical data loss.
- fusion-strip-*.png shows course model predictions for Paraguay_1029191, test row 47 counting from zero. Each step masks another 128 rows from the bottom in all six standardised optical bands. The display hides invalid paired sensor coverage. The per-chip IoUs use the common evaluation mask. These are model outputs and do not constitute reference flood products.

See the [experiment notes](../../sources/README.md#data-fusion-evidence). AI assisted with diagrams, analysis and writing.
