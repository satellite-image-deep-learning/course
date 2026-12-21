# Sentinel-1 figures

The course uses [Cloud to Street's Sen1Floods11](https://github.com/cloudtostreet/Sen1Floods11) v1.1 by Derrick Bonafilia, Beth Tellman, Tyler Anderson and Erica Issenberg (2020). Contains modified Copernicus Sentinel data (2016–2019). The [source](https://storage.googleapis.com/sen1floods11/v1.1/catalog/sen1floods11_hand_labeled_source/collection.json) and [label](https://storage.googleapis.com/sen1floods11/v1.1/catalog/sen1floods11_hand_labeled_label/collection.json) STAC collections record a proprietary licence. Public download access does not establish redistribution rights. The [lab](../../notebooks/sar.ipynb) fetches chips from Cloud to Street and displays them locally. No input or label rasters are distributed in this repository.

- scattering.svg is an original schematic. Arrow lengths and paths are illustrative.
- sar-scales.png and sar-scatter.png show aggregate distributions and pairs of measurements sampled from the training split. The colours in the scatter identify the reference class.
- sar-events.png shows pooled water IoU by event for the five course experiments.
- sar-predictions.png shows binary outputs for Bolivia chip 103757. The inputs are VV and VH backscatter in dB. The outputs are course predictions, not official water products.

See the [run notes](../../sources/README.md#sar-evidence). AI assisted with research, code, figures and prose.
