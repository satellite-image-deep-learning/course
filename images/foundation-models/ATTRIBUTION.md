# OlmoEarth and PASTIS100 figures

Contains modified Copernicus Sentinel data (2018–2019). Imagery and labels from [PASTIS-R](https://doi.org/10.5281/zenodo.5735646) by Vivien Sainte Fare Garnot and Loic Landrieu, via [TorchGeo's PASTIS100](https://huggingface.co/datasets/torchgeo/PASTIS-R-100), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Ai2 supplied [OlmoEarth v1.2 Tiny](https://huggingface.co/allenai/OlmoEarth-v1_2-Tiny). The [OlmoEarth Artifact License](OlmoEarth-Artifact-License.txt) accompanies this work. The Section 2 restrictions apply to OlmoEarth derivatives including the derived features and figures. You must observe them and include and require them in downstream distribution.

The [notebook](../../notebooks/foundation-models.ipynb) generated the five PNGs. The course selected acquisitions, outlined parcels, stretched RGB, aggregated features and evaluated six crop classes.

- olmo-season.png follows the largest retained instance in patch 10000.
- olmo-pca.png combines a July view, the first three principal components of the same patch's feature grid and the field fraction per cell.
- olmo-neighbours.png shows validation patch 10002 instance 3 and five fields retrieved from the training pool.
- olmo-curve.png shows mean test macro F1 and one population standard deviation across five draws.
- olmo-errors.png shows the linear probe's test counts at seed 42 and 50 examples per class.
- transfer.svg is an original course diagram illustrating pretraining and transfer.

AI assisted with writing, diagrams and analysis code.
