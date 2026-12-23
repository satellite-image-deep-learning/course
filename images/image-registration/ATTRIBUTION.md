# Image registration figures

The road, tie point and match figures contain modified Copernicus Sentinel data (2020) and USDA Farm Service Agency NAIP imagery from [OpenSR-Test](https://huggingface.co/datasets/isp-uv-es/opensr-test), ROI_02524, 1 May 2020. See [Cesar Aybar's benchmark licence](../super-resolution/OpenSR-Test-LICENSE.txt). The plots use RGB bands, contrast stretching, cropping, resampling, a simulated shift, overlays and annotated correspondences.

The radar, check and residual figures use Maxar Open Data Program optical imagery, Umbra SAR imagery and SpaceNet Partners' tie points from the [SpaceNet 9 public training archive](https://github.com/SpaceNetChallenge/SpaceNet9), pair 02 / 01. Cropped, smoothed, resampled, contrast-stretched and annotated for this course. The archive includes [its own notice](SpaceNet9-LICENSE.txt) and open data protocol specifying [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). These figures are for non-commercial use. The course code licence does not replace the imagery terms.

The grid illustration uses synthetic coordinates. [Plotting code](../../sources/image-registration/diagrams.py) and [run notes](../../sources/README.md#image-registration-evidence) document the figures. Codex assisted with the plots and text.
