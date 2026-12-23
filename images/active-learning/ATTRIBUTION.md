# Active learning figures and review pack

Contains modified Copernicus Sentinel data (2018–2019). PASTIS-R imagery, crop labels, parcel rasters and footprints by Vivien Sainte Fare Garnot and Loic Landrieu, [archive](https://doi.org/10.5281/zenodo.5735646) via [TorchGeo PASTIS100](https://huggingface.co/datasets/torchgeo/PASTIS-R-100), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The course used [Ai2 OlmoEarth v1.2 Tiny](https://huggingface.co/allenai/OlmoEarth-v1_2-Tiny). The [OlmoEarth Artifact License](../foundation-models/OlmoEarth-Artifact-License.txt) accompanies these materials and is also included in the ZIP. You must follow Section 2 and require those use restrictions in all downstream distribution of OlmoEarth derivatives, including material derived from the model outputs.

The [notebook](../../notebooks/active-learning.ipynb) generates these illustrations and the ZIP. See [run notes](../../sources/README.md#active-learning-evidence).

- choices.png shows two dates and a model score distribution for three training candidates from seed 0. The yellow boundaries come from the instance masks. The display clips visible reflectance values scaled by 3,000.
- curves.png plots mean validation macro F1 with one population standard deviation over ten starts. The bar chart pairs the two methods by seed.
- visits.png displays training patch centres in UTM zone 30N and the four first-round selections from seed 0. Ring area encodes the number of requests.
- review.png shows patch 10007 and the two selected field fragments read back from the exported polygons and rasters.
- field-review.zip contains an unlabelled review layer, 16 display-only RGB GeoTIFFs from 22 April and 16 July 2019, a readme and the Ai2 licence. The polygons follow 10 m raster boundaries. These are survey examples and cannot establish legal land boundaries.

AI assisted with research, code, writing and plots.
