# Deep learning with satellite and aerial imagery

Learn by answering practical questions with satellite and aerial imagery. Across 21 chapters and 23 runnable notebooks, you’ll train models, compare their predictions with independent observations where available and decide whether the result is useful for a mapping task.

[Start with image classification](https://satellite-image-deep-learning.github.io/course/classification.html) · [Find a question in the course guide](https://satellite-image-deep-learning.github.io/course/#course-guide) · [Notebook setup and CPU timings](notebooks/README.md)

| Chapters | What you’ll do | Concepts |
|---|---|---|
| 1–3 | Classify land cover, map buildings and find changes | PyTorch, semantic segmentation and paired images |
| 4–6 | Count aircraft, separate fields and estimate canopy height | Object detection, instance segmentation and regression |
| 7–9 | Identify crops and [choose fields to label](active-learning.qmd) | Time series, foundation models and active learning |
| 10 | [Search satellite images with words](vision-language-models.qmd) | Vision-language models, prompts and retrieval metrics |
| 11–12 | Map water when optical observations are missing | Radar and data fusion |
| 13–15 | Mask clouds, [reconstruct missing observations](cloud-removal.qmd) and test finer detail | Cloud detection, temporal interpolation, U-TILISE and super-resolution |
| 16 | [Build a dataset from Sentinel-2 and NAIP](dataset-creation.qmd) | rslearn, GeoTIFF annotation and spatial and temporal splits |
| 17 | [Prepare Sentinel-2 imagery for a model](image-preprocessing.qmd) | Grid alignment, normalisation and missing observations |
| 18 | [Align images across resolutions and sensors](image-registration.qmd) | Tie points, warping, RANSAC, LoFTR and XoFTR |
| 19 | [Test data augmentation on a new flood event](augmentation.qmd) | Spatial transforms, multispectral gains, band dropout and test-time augmentation |
| 20 | [Combine tiled predictions and check a map in RustGIS](prediction.qmd) | Box merging, probability blending and georeferenced outputs |
| 21 | [Decide which land-cover predictions to review](uncertainty.qmd) | Uncertainty, temperature scaling, ensembles and selective classification |

Read the worked examples on the [course website](https://satellite-image-deep-learning.github.io/course/) or run the notebooks in Colab. Start with basic Python and tensors. The [first notebook](notebooks/classification.ipynb) uses plain PyTorch on CPU. The [second](notebooks/classification-torchgeo.ipynb) introduces TorchGeo and Lightning.

For your own mapping project, start with [dataset creation](#run-the-dataset-creation-lab), check your [input grids and bands](#run-the-image-preprocessing-lab), [register the images](#run-the-image-registration-lab), [compare augmentations](#run-the-data-augmentation-lab), [combine predictions into a map](#run-the-prediction-and-post-processing-lab) and [check model confidence](#run-the-uncertainty-and-calibration-lab). Each lab runs independently and includes a CPU option.

Created by [Robin Cole](https://www.linkedin.com/in/robmarkcole/).

## Reuse and attribution

The [BSD 3-Clause licence](LICENSE) covers original course material and code. Datasets, imagery, weights and third-party code have their own terms, including some research-only or non-commercial restrictions. Read the chapter credits and [source notes](sources/README.md) before sharing outputs or reusing material.

## Contributing

Found a mistake or a notebook that won’t run? [Search existing issues](https://github.com/satellite-image-deep-learning/course/issues) and add details to a matching report, or [open a new issue](https://github.com/satellite-image-deep-learning/course/issues/new). Include the chapter link and what you expected to happen. For notebook problems, include the failing cell, error message and runtime (Colab or local, CPU or GPU). Remove credentials and private data before sharing logs.

To propose a fix, work on a branch in your fork or in this repository if you have write access. Read the [contribution guidelines](AGENTS.md) and [chapter template](STYLE_GUIDE.md). Keep published URLs working and run the [site checks](#build-and-check). In your pull request, describe the change, what you tested and any AI assistance.

For notebook changes, keep the CPU option and run all cells in a fresh environment. Record package versions, the data split, runtime and results in the [run notes](sources/README.md). Leave data, weights and executed notebooks out of Git. Ask an independent reviewer to run the notebook in a fresh Colab runtime before marking it verified.

## Build and check

Install Quarto and Python 3.12. Run from the repository root.

```sh
quarto render --fail-if-warnings
python3 tools/validate_course.py
quarto preview
```

The validator checks rendered pages, sharing metadata, image and video descriptions, exercise controls, assets, local anchors, reading order, headings, citations and notebook links. It does not contact third-party sites. GitHub Actions validates the site on feature branches and pull requests. The separate Notebook runs workflow executes all labs when notebooks or that workflow change. It also supports manual runs. The publishing workflow checks the site again on main and deploys the rendered files to the root of gh-pages. Keep Pages configured for that branch. No custom domain is required.

## Run the classification labs

Open either notebook in Google Colab with a CPU runtime and run all cells. For local verification use a fresh Python environment.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install nbconvert ipykernel
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1200 notebooks/classification.ipynb
```

Each notebook has its own install cell. The first downloads about 95 MB from Zenodo and saves its split plus eurosat-rgb.pt (selected weights and class names). For the second, run the same command with notebooks/classification-torchgeo.ipynb in a separate environment. It installs TorchGeo and downloads the 2.07 GB EuroSAT multispectral archive. Allow 3 GB for data. The notebook checks the original split digest, extracts only 1,500 TIFFs and caches their tensors in memory. CUDA runs three paired seeds, CPU runs one by default. Both commands write executed notebooks under notebooks/. Keep these files local. See the [reference run](sources/README.md) for versions and results.

## Run the building segmentation lab

Open [segmentation.ipynb](notebooks/segmentation.ipynb) in a fresh Colab runtime, preferably with a GPU. For CPU verification use the same local setup as above.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/segmentation.ipynb
```

The lab downloads the LandCover.ai archive (1.02 GB) and a pretrained ResNet-18 encoder. Allow 2 GB for data and model files. Keep building-split.csv, building-unet.pt and buildings.png outside Git. The data and [two derived figures](images/segmentation/ATTRIBUTION.md) have separate CC BY-NC-SA 4.0 terms.

## Run the change detection lab

Use [change-detection.ipynb](notebooks/change-detection.ipynb) in a fresh GPU runtime or the CPU environment above.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/change-detection.ipynb
```

Allow 6 GB for the archives and extracted files. The three LEVIR-CD archives total 2.46 GB. The lab also downloads ResNet-18 weights and holds training features in memory. Keep the imagery, annotations, executed notebook, levir-change.pt and change-mask.png out of Git. [LEVIR-CD terms](https://justchenhao.github.io/LEVIR/) limit images and annotations to academic use and require compliance with Google Earth terms.

## Run the aircraft detection lab

Open [object-detection.ipynb](notebooks/object-detection.ipynb) in a fresh Colab runtime or use the CPU setup above.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/object-detection.ipynb
```

[NWPU VHR-10](https://gcheng-nwpu.github.io/) is for research use only. Allow 1 GB on disk plus Python packages. Keep the data, executed notebook and aircraft.pt local.

## Run the rotated box lab

Open [rotated-boxes.ipynb](notebooks/rotated-boxes.ipynb) in a fresh CPU runtime. Compare two lorries near Dordrecht with aircraft at three airports. The lab downloads about 135 MB of RF-DETR-Seg Nano weights and aerial imagery, plus Python packages. You can run it independently of the Faster R-CNN lab.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/rotated-boxes.ipynb
```

The lab writes `lorries-rotated.png` and `hayward-rotated.png`. See the [run record](sources/README.md#rotated-box-evidence), [lorry image credits](images/object-detection/ATTRIBUTION.md) and [aircraft credits](images/dataset-creation/ATTRIBUTION.md).

## Run the field instance segmentation lab

Open [instance-segmentation.ipynb](notebooks/instance-segmentation.ipynb) in a fresh Colab GPU runtime or use the CPU setup above.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/instance-segmentation.ipynb
```

Allow 3 GB for the Luxembourg FTW data, weights and results plus the Python environment. GPU training uses 643 complete tiles. CPU training uses 320 central crops. Both evaluate all 81 validation and 84 test tiles. The notebook writes fields.pt and fields.geojson in its working directory. See [data credits](images/instance-segmentation/ATTRIBUTION.md) and the [run record](sources/README.md#field-instance-segmentation-evidence).

## Run pixelwise regression

Open [the notebook](notebooks/regression.ipynb) in Colab with a GPU or run it locally with Jupyter. The lab installs TorchGeo 0.10.1. It transfers about 381 MB of Open-Canopy and 47 MB of weights. Allow 7 GB of disk space plus dependencies. Files under `data/open-canopy` are partial GeoTIFFs for the selected windows only. Delete that cache to start fresh.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/regression.ipynb
```

The CPU path trains for eight epochs on 128-pixel crops. CUDA uses 16 epochs on 192-pixel crops. Both paths evaluate all 128 full test tiles and save two checkpoints and two single-tile GeoTIFFs in the working directory. See [canopy height evidence](sources/README.md#canopy-height-evidence) for the sampling method.

## Run the crop mapping lab

Open [time-series.ipynb](notebooks/time-series.ipynb) in a fresh Colab GPU runtime or use the CPU setup above.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/time-series.ipynb
```

Allow 6 GB on disk plus the environment. TorchGeo downloads a 2.04 GB PASTIS100 archive into data/pastis100. Keep this separate from full PASTIS-R. The notebook also downloads the original U-TAE code at a pinned revision. Keep the three trained models and pastis-inputs.pt together. See [data credits](images/time-series/ATTRIBUTION.md) and [run notes](sources/README.md#time-series-evidence).

## Run the foundation models lab

Open [foundation-models.ipynb](notebooks/foundation-models.ipynb) in a fresh Colab runtime or run the command below in a separate Python 3.12 environment with PyTorch, torchvision, ipykernel and nbconvert. The lab keeps the installed PyTorch pair and installs the OlmoEarth 0.1.3 inference wheel without dependency resolution. See [environment and results](sources/README.md#foundation-model-evidence).

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/foundation-models.ipynb
```

Allow 6 GB plus dependencies. The lab reuses the PASTIS100 cache and downloads Ai2's OlmoEarth v1.2 Tiny (107 MB). It writes olmo-fields.npz and five figures. The [OlmoEarth Artifact License](images/foundation-models/OlmoEarth-Artifact-License.txt) applies to the checkpoint. Follow its Section 2 restrictions for derivatives and require them in downstream distribution. See [figure credits](images/foundation-models/ATTRIBUTION.md).

## Run the active learning lab

Open [active-learning.ipynb](notebooks/active-learning.ipynb) in a fresh CPU or GPU runtime. For local testing use the foundation models setup above. The notebook stands alone and can reuse the PASTIS100 archive and OlmoEarth v1.2 Tiny weights. Allow 6 GB plus packages. A fresh run downloads 2.04 GB of data and 107 MB of weights.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/active-learning.ipynb
```

The lab writes validation and test tables, plots and review files under `active-results/` and creates `field-review.zip`. For the [RustGIS walkthrough](active-learning.qmd#rustgis), you can also use the [example pack](images/active-learning/field-review.zip). Follow the included Ai2 licence and pass on its Section 2 restrictions. See the [experiment record](sources/README.md#active-learning-evidence).

## Run the vision-language models lab

Open [vision-language-models.ipynb](notebooks/vision-language-models.ipynb) in a fresh Colab CPU or GPU runtime or use the local CPU setup above. Allow about 1.31 GB for EuroSAT RGB and the two ViT-B/32 checkpoints, plus Python packages.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/vision-language-models.ipynb
```

Edit the final search cell to try your own description without encoding the images again. The notebook writes two indexes, metrics, figures and a shortlist under `search-results/`. See the [run notes](sources/README.md#vision-language-models-evidence) and [image credits](images/vision-language-models/ATTRIBUTION.md).

## Run the Sentinel-1 lab

Open [sar.ipynb](notebooks/sar.ipynb) in a fresh Colab GPU runtime or use the local CPU setup above.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/sar.ipynb
```

Reserve 2 GB plus the Python environment. The lab downloads about 734 MB from Cloud to Street and 47 MB of pretrained weights. It caches the files in data/sen1floods11, trains three models, and saves sar-VV.pt, sar-VH.pt, sar-Both.pt and sar-water.tif. Delete the cache to repeat the download. See [SAR evidence](sources/README.md#sar-evidence) for preprocessing, licences and runs.

## Run the data fusion lab

Use a fresh Colab GPU runtime for [data-fusion.ipynb](notebooks/data-fusion.ipynb) or use the local CPU setup above.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/data-fusion.ipynb
```

Reserve 3 GB on disk plus packages. The notebook reuses the Sen1Floods11 cache in data/sen1floods11. A cold start downloads 1.75 GB of data and about 47 MB of encoder weights. Keep fusion-S1.pt, fusion-S2.pt and fusion-Early.pt to make predictions. The late ensemble averages outputs of the first two. See [data and run notes](sources/README.md#data-fusion-evidence).

## Run the clouds lab

Use a fresh Colab GPU runtime for [clouds.ipynb](notebooks/clouds.ipynb) or the local CPU setup above.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/clouds.ipynb
```

Reserve 1 GB of disk space plus packages and about 8 GB of available RAM. The lab caches 700 MB of CloudSEN12+ TIFF pairs and a 27 MB V2 checkpoint in data/cloudsen12. The ImageNet encoder downloads separately. Keep cloud-course.pt for inference and cloud-ndvi.tif for GIS. See [clouds evidence](sources/README.md#clouds-evidence).

## Run the cloud removal lab

Open [cloud-removal.ipynb](notebooks/cloud-removal.ipynb) in a fresh Colab CPU or GPU runtime or use the local Python 3.12 environment described above. It downloads about 112 MB of data, inference code and weights plus Python packages. The [EarthNet2021 terms](images/cloud-removal/EarthNet2021-LICENSE.txt) restrict the data and adapted figures to non-commercial use.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/cloud-removal.ipynb
```

The notebook compares three temporal baselines and pretrained U-TILISE. It writes scores, figures and a four-band reconstruction with pixel status under `removal-results/`. See the [run notes](sources/README.md#cloud-removal-evidence) and [figure credits](images/cloud-removal/ATTRIBUTION.md).

## Run the super-resolution lab

Open [super-resolution.ipynb](notebooks/super-resolution.ipynb) in a fresh Colab GPU runtime or use the local CPU setup above.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/super-resolution.ipynb
```

Allow 2 GB of disk space plus packages. The lab caches OpenSR-Test NAIP pairs and two pretrained models in data/opensr. CUDA downloads 1.27 GB for 62 scenes. CPU downloads 1.15 GB for eight. Set full to False in the notebook for the same small selection on GPU. Save sr-opensr.tif, sr-scores.csv and sr-seeds.csv. See [super-resolution evidence](sources/README.md#super-resolution-evidence).

## Run the dataset creation lab

Open [dataset-creation.ipynb](notebooks/dataset-creation.ipynb) on a Colab CPU or use the local setup above. The [Folsom Lake example](images/dataset-creation/lake.zip) includes catalogue records and an optional [rslearn acquisition script](sources/dataset-creation/acquire.py). The [aircraft example](images/dataset-creation/aircraft.zip) includes rotated boxes for conversion to COCO.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/dataset-creation.ipynb
```

The default run downloads about 2 MB plus packages and writes `lake-training.zip` and `aircraft-coco.zip`. You can use the supplied annotations without installing a GIS. See the [run notes](sources/README.md#dataset-creation-evidence).

## Run the image preprocessing lab

Open [image-preprocessing.ipynb](notebooks/image-preprocessing.ipynb) in a fresh Colab CPU runtime or use the local setup above. The lab downloads 15.2 MB of CloudSEN12+ imagery and masks. It builds a five-date tensor in memory and writes three figures. See the [run notes](sources/README.md#image-preprocessing-evidence) and [figure credits](images/image-preprocessing/ATTRIBUTION.md).

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/image-preprocessing.ipynb
```

## Run the image registration lab

Use [image-registration.ipynb](notebooks/image-registration.ipynb) in a fresh Colab runtime or a local Python 3.12 environment with PyTorch, torchvision, ipykernel and nbconvert. CPU and CUDA use the same images. Allow 495 MB of downloads plus packages and 1 GB of working space. The [SpaceNet 9 archive terms](images/image-registration/SpaceNet9-LICENSE.txt) restrict imagery use to non-commercial purposes.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/image-registration.ipynb
```

Delete `data/registration` in the notebook working directory for a cold run. Open `registration-rgb.tif` and `registration-sar.tif` together in a GIS. See the [run record](sources/README.md#image-registration-evidence) for controls, checks and model versions.

## Run the data augmentation lab

Open [augmentation.ipynb](notebooks/augmentation.ipynb) in a fresh Colab GPU runtime or use the local CPU setup above. Allow 2 GB plus packages. The lab downloads 1.02 GB of Sen1Floods11 optical images and labels plus about 47 MB of encoder weights. It reuses the data fusion cache in `data/sen1floods11`.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/augmentation.ipynb
```

Both paths fit five models, score the standard test and Bolivia, repeat the standard test without near-infrared and compare one view with four rotations at inference. Keep the checkpoints, plots and scores under `augmentation-results/` local. See the [run notes](sources/README.md#data-augmentation-evidence) and [data credits](images/augmentation/ATTRIBUTION.md).

## Run the prediction and post-processing lab

Open [prediction.ipynb](notebooks/prediction.ipynb) on a Colab CPU or use a local environment with PyTorch and torchvision. The default run downloads about 8 MB plus packages and reuses saved predictions. The optional live examples use `aircraft.pt` from [object detection](#run-the-aircraft-detection-lab) or `fields.pt` from [instance segmentation](#run-the-field-instance-segmentation-lab).

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/prediction.ipynb
```

Open `prediction-map.zip` from the notebook or [download the example map](images/prediction/prediction-map.zip) to follow the [RustGIS walkthrough](prediction.qmd#rustgis). See the [run notes](sources/README.md#prediction-and-post-processing-evidence).

## Run the uncertainty and calibration lab

Open [uncertainty.ipynb](notebooks/uncertainty.ipynb) in a fresh Colab runtime or use the local CPU setup above. The lab downloads the 95 MB EuroSAT RGB archive unless it’s already cached. It trains three small classifiers from scratch. No chapter 1 checkpoint is needed.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/uncertainty.ipynb
```

Keep the split, figures and review queue in `uncertainty-results/` local. See the [run notes](sources/README.md#uncertainty-and-calibration-evidence) and [EuroSAT licence](images/classification/EuroSAT-LICENSE.txt).

## Prepare chapter sources

With a local checkout of [techniques](https://github.com/satellite-image-deep-learning/techniques), generate a candidate list using standard Python. Replace the checkout path if needed.

```sh
python3 tools/extract_resources.py ../techniques Classification EuroSAT > /tmp/eurosat-candidates.json
diff -u sources/classification.json /tmp/eurosat-candidates.json
```

Review the diff and copy selected updates into sources/. See [source notes](sources/README.md), [authoring instructions](AGENTS.md) and the [chapter template](STYLE_GUIDE.md).

## Further learning

- [Geospatial Python](https://carpentries-incubator.github.io/geospatial-python/) covers the raster and vector data skills used in mapping workflows.
- [Learn PyTorch for Deep Learning](https://github.com/mrdbourke/pytorch-deep-learning) introduces tensors, training loops and computer vision.
- [Practical Deep Learning for Coders](https://course.fast.ai/) offers more practice building and evaluating models with fastai and PyTorch.
