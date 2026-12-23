# Cloud removal figures

Contains modified Copernicus Sentinel data (2018–2019). EarthNet2021 © 2020 Max Planck Institute for Biogeochemistry, Vitus Benson, Christian Requena-Mesa and Markus Reichstein. See the [source archive](https://huggingface.co/datasets/earthnet2021/earthnet2021/blob/6e568fe04e826fd42e2c8ef29e3501723b7d1ef5/ood/ood_028.tar.gz), [paper](https://arxiv.org/abs/2104.10066) and [original notice](EarthNet2021-LICENSE.txt). The data and these adapted figures are licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

The [lab](../../notebooks/cloud-removal.ipynb) sorts the 14 paired time series in the archive by ID, numbered from zero. All illustrated images are from Sentinel-2 tile 33VXK. It applies a common display stretch to RGB reflectances, overlays masks and compares reconstructed values from [U-TILISE](https://github.com/prs-eth/U-TILISE) and interpolation.

- `real.png` shows cube 9 on 16 June 2019 with its original mask, estimates and pixel status.
- `reconstruction.png` shows cube 12 on 30 August, 4 September and 19 September 2019. The middle date has an extra mask borrowed from cube 13.
- `pixel.png` marks row 29, column 47 on the reference view of cube 12 and plots the nearest clear observations and estimates.
- `ndvi.png` compares errors on cube 8 on 16 June 2019 using an extra mask from cube 9.

The [run record](../../sources/README.md#cloud-removal-evidence) identifies data, code and weights. AI assisted with the plotting code and captions.
