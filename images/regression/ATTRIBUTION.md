# Canopy height figures

The [lab](../../notebooks/regression.ipynb) generated the five PNGs from [Open-Canopy](https://huggingface.co/datasets/AI4Forest/Open-Canopy) by Fogel et al., SPOT 6/7 via DINAMIS and IGN LiDAR HD, France, 2022. Source data under the [Etalab Open Licence 2.0](https://github.com/etalab/licence-ouverte). See [sampling and environment](../../sources/README.md#canopy-height-evidence).

- canopy-input.png shows training window 0 with RGB scaled for display, validity mask and heights in metres.
- canopy-hist.png counts valid training pixels in one-metre bins to 50 m. There are 23 higher values.
- canopy-maps.png and canopy-profile.png show test window 4 and its centre row with predictions from the CPU run.
- canopy-density.png bins valid test predictions and reference heights to 40 m for display. Metrics include the full range.
- lidar.svg is an original course illustration with hypothetical elevations. It is schematic and the axes have different scales.

The diagram and plotting code were created with AI assistance.
