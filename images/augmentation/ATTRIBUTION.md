# Data augmentation figures

The [notebook](../../notebooks/augmentation.ipynb) creates these figures under `augmentation-results/`. The imagery and reference labels come from Cloud to Street’s [Sen1Floods11 v1.1](https://github.com/cloudtostreet/Sen1Floods11) by Derrick Bonafilia, Beth Tellman, Tyler Anderson and Erica Issenberg (2020). Contains modified Copernicus Sentinel data (2016–2019). The publisher lists proprietary terms in both the [imagery](https://storage.googleapis.com/sen1floods11/v1.1/catalog/sen1floods11_hand_labeled_source/collection.json) and [label](https://storage.googleapis.com/sen1floods11/v1.1/catalog/sen1floods11_hand_labeled_label/collection.json) collections. The lab retrieves the files from the publisher. No source TIFFs or checkpoints are distributed here.

- geometry.jpg and radiometry.jpg illustrate transformations of Paraguay_149787 from the training split. The final red outline in geometry.jpg is deliberately misaligned. Each displayed band uses a fixed percentile stretch and square root for visibility.
- spectra.png plots band medians for sampled training pixels. Water uses 85,287 reference pixels. The 348,999 high-NDVI and 131,045 bright low-NDVI pixels are illustrative subsets of labelled land.
- mixing.png uses original synthetic arrays to illustrate mixing inputs and targets.
- training.png and scores.png compare five CPU training runs and their pooled evaluations.
- bolivia.png compares predictions on Bolivia_129334, the chip with the most labelled water in the Bolivia split.
- views.png shows the input and model B predictions on Paraguay_1029191 from the standard test.
- examples.png compares C and E with near-infrared withheld. Among standard test chips with at least 1,000 water pixels it shows the largest and smallest changes in per-chip water IoU.

These are educational illustrations. See the [experiment notes](../../sources/README.md#data-augmentation-evidence) for methods and results. AI assisted with analysis, figures and writing.
