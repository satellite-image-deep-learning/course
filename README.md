# Deep learning with satellite and aerial imagery

[Course website](https://satellite-image-deep-learning.github.io/course/) · [Classification lesson](classification.qmd) · [EuroSAT notebook](notebooks/classification.ipynb)

The [Quarto](https://quarto.org/) website publishes static lessons. Notebooks run separately in Colab. The first CPU lab teaches the PyTorch training loop. The [second lab](notebooks/classification-torchgeo.ipynb) uses TorchGeo and Lightning to compare RGB and multispectral inputs. The [segmentation lesson](segmentation.qmd) uses a U-Net to map buildings. The [change detection lesson](change-detection.qmd) uses a shared encoder to find changes between two dates. The [object detection lesson](object-detection.qmd) fine-tunes Faster R-CNN to count aircraft. The [instance segmentation lesson](instance-segmentation.qmd) maps individual fields with U-Net and watershed. The [time-series lesson](time-series.qmd) compares an MLP, LSTM and U-TAE on PASTIS100. The [pixelwise regression lesson](regression.qmd) estimates canopy height using Open-Canopy. The [foundation models lesson](foundation-models.qmd) explores how many labelled fields a frozen OlmoEarth encoder needs. The [SAR lesson](sar.qmd) maps water with Sentinel-1 VV and VH. The [data fusion lesson](data-fusion.qmd) combines Sentinel-1 and Sentinel-2 to test what happens when optical observations go missing. The [clouds lesson](clouds.qmd) compares four approaches on CloudSEN12+ and measures the impact on NDVI. The [super-resolution lesson](super-resolution.qmd) evaluates Sentinel-2 reconstructions against NAIP aerial imagery with ESA OpenSR. Other chapters are works in progress.

## Build and check

Install Quarto and Python 3.12. Run from the repository root.

```sh
quarto render --fail-if-warnings
python3 tools/validate_course.py
quarto preview
```

The validator checks rendered pages, assets, local anchors, citations and notebook links. It does not contact third-party sites. GitHub Actions validates the site on feature branches and pull requests. The separate Notebook runs workflow executes all labs when notebooks or that workflow change. It also supports manual runs. The publishing workflow checks the site again on main and deploys the rendered files to the root of gh-pages. Keep Pages configured for that branch. No custom domain is required.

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

## Run the field instance segmentation lab

Open [instance-segmentation.ipynb](notebooks/instance-segmentation.ipynb) in a fresh Colab GPU runtime or use the CPU setup above.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/instance-segmentation.ipynb
```

Allow 3 GB for the Luxembourg FTW data, weights and results plus the Python environment. GPU training uses 643 complete tiles. CPU training uses 320 central crops. Both evaluate all 81 validation and 84 test tiles. The notebook writes fields.pt and fields.geojson in its working directory. See [data credits](images/instance-segmentation/ATTRIBUTION.md) and the [run record](sources/README.md#field-instance-segmentation-evidence).

## Run the crop mapping lab

Open [time-series.ipynb](notebooks/time-series.ipynb) in a fresh Colab GPU runtime or use the CPU setup above.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/time-series.ipynb
```

Allow 6 GB on disk plus the environment. TorchGeo downloads a 2.04 GB PASTIS100 archive into data/pastis100. Keep this separate from full PASTIS-R. The notebook also downloads the original U-TAE code at a pinned revision. Keep the three trained models and pastis-inputs.pt together. See [data credits](images/time-series/ATTRIBUTION.md) and [run notes](sources/README.md#time-series-evidence).

## Run pixelwise regression

Open [the notebook](notebooks/regression.ipynb) in Colab with a GPU or run it locally with Jupyter. The lab installs TorchGeo 0.10.1. It transfers about 381 MB of Open-Canopy and 47 MB of weights. Allow 7 GB of disk space plus dependencies. Files under `data/open-canopy` are partial GeoTIFFs for the selected windows only. Delete that cache to start fresh.

The CPU path trains for eight epochs on 128-pixel crops. CUDA uses 16 epochs on 192-pixel crops. Both paths evaluate all 128 full test tiles and save two checkpoints and two single-tile GeoTIFFs in the working directory. See [canopy height evidence](sources/README.md#canopy-height-evidence) for the sampling method.

## Run the foundation models lab

Open [foundation-models.ipynb](notebooks/foundation-models.ipynb) in a fresh Colab runtime or run the command below in a separate Python 3.12 environment with PyTorch, torchvision, ipykernel and nbconvert. The lab keeps the installed PyTorch pair and installs the OlmoEarth 0.1.3 inference wheel without dependency resolution. See [environment and results](sources/README.md#foundation-model-evidence).

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/foundation-models.ipynb
```

Allow 6 GB plus dependencies. The lab reuses the PASTIS100 cache and downloads Ai2's OlmoEarth v1.2 Tiny (107 MB). It writes olmo-fields.npz and five figures. The [OlmoEarth Artifact License](images/foundation-models/OlmoEarth-Artifact-License.txt) applies to the checkpoint. Follow its Section 2 restrictions for derivatives and require them in downstream distribution. See [figure credits](images/foundation-models/ATTRIBUTION.md).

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

## Run the super-resolution lab

Open [super-resolution.ipynb](notebooks/super-resolution.ipynb) in a fresh Colab GPU runtime or use the local CPU setup above.

```sh
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/super-resolution.ipynb
```

Allow 2 GB of disk space plus packages. The lab caches OpenSR-Test NAIP pairs and two pretrained models in data/opensr. CUDA downloads 1.27 GB for 62 scenes. CPU downloads 1.15 GB for eight. Set full to False in the notebook for the same small selection on GPU. Save sr-opensr.tif, sr-scores.csv and sr-seeds.csv. See [super-resolution evidence](sources/README.md#super-resolution-evidence).

## Prepare chapter sources

With a local checkout of [techniques](https://github.com/satellite-image-deep-learning/techniques), generate a candidate list using standard Python. Replace the checkout path if needed.

```sh
python3 tools/extract_resources.py ../techniques Classification EuroSAT > /tmp/eurosat-candidates.json
diff -u sources/classification.json /tmp/eurosat-candidates.json
```

Review the diff and copy selected updates into sources/. See [source notes](sources/README.md), [authoring instructions](AGENTS.md) and the [chapter template](STYLE_GUIDE.md).

## Contributing
Contributions are welcome! Each chapter has an Issue on this repository, feel free to comment on these issues and if you decided to work on a chapter, assign the relevant issue to yourself. Then create a fork of this repository with your changes and make a pull request. Note that notebooks must be runnable in the Google Colab environment. Useful links below:

- [Markdown Basics](https://quarto.org/docs/authoring/markdown-basics.html)
- [Quarto VS Code Extension](https://marketplace.visualstudio.com/items?itemName=quarto.quarto)

## Using Quarto
- Either use the CLI or the tools in VSCode
- To preview the website in the browser: `quarto preview`

## Other courses
Whilst this course is under development, you are encouraged to check out these other courses
* [Introduction to Geospatial Raster and Vector Data with Python](https://carpentries-incubator.github.io/geospatial-python/aio/index.html) -> an intro course on a single page
* [Manning: Monitoring Changes in Surface Water Using Satellite Image Data](https://liveproject.manning.com/course/106/monitoring-changes-in-surface-water-using-satellite-image-data?)
* [Automating GIS processes](https://automating-gis-processes.github.io/2016/index.html) includes a lesson on automating raster data processing
* For deep learning checkout the [fastai course](https://course.fast.ai/) which uses the fastai library & pytorch
* [pyimagesearch.com](https://www.pyimagesearch.com/) hosts courses and plenty of material using opencv and keras
* Official opencv courses on opencv.org
* [TensorFlow Developer Professional Certificate](https://www.coursera.org/professional-certificates/tensorflow-in-practice)
* [Geospatial_Python_CourseV1](https://github.com/acgeospatial/Geospatial_Python_CourseV1) -> a collection of blog posts turned into a course format
* [Satellite Machine Learning Training](http://devseed.com/sat-ml-training/) -> lessons on how to apply Machine Learning analysis to satellite data
* [DL-for-satellite-image-analysis](https://github.com/gicait/DL-for-satellite-image-analysis) -> short and minimalistic examples covering fundamentals of Deep Learning for Satellite Image Analysis using Jupyter notebooks, created by [lakmalnd](https://github.com/lakmalnd)
* [Machine Learning on Earth Observation: ML4EO Bootcamp](https://online.atingi.org/course/view.php?id=1107%27)
* [Deep Learning DIY](https://dataflowr.github.io/website/)
* [UvA Deep Learning Tutorials](https://uvadlc-notebooks.readthedocs.io/en/latest/index.html)
* [Practical Data Science Specialization](https://www.coursera.org/specializations/practical-data-science) -> AWS specific, develop and scale your data science projects into the cloud using Amazon SageMaker
* [Disaster Risk Monitoring Using Satellite Imagery by NVIDIA](https://courses.nvidia.com/courses/course-v1:DLI+S-ES-01+V1/)
* [Course materials for: Geospatial Data Science](https://github.com/mszell/geospatialdatascience)
* [Data-Science-For-Beginners](https://github.com/microsoft/Data-Science-For-Beginners) -> by Microsoft
* [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) -> by Microsoft
* [Remote Sensing Tutorials](https://www.nrcan.gc.ca/maps-tools-and-publications/satellite-imagery-and-air-photos/tutorial-fundamentals-remote-sensing/9309) -> by the Canada Centre for Mapping and Earth Observation
* [RUS Copernicus Training](https://www.youtube.com/channel/UCB01WjameYMvL7-XfI8vRIA)
* [Practical Deep Learning for Coders](https://course.fast.ai/) -> the popular course by Jeremy Howard using fast.ai
* [engn3903](https://github.com/nicolasyounes/engn3903) -> Environmental Sensing, Mapping and Modelling
* [PyTorch Fundamentals](https://docs.microsoft.com/en-us/learn/paths/pytorch-fundamentals/) -> 4 hour course by Microsoft
* [pytorch-deep-learning](https://github.com/mrdbourke/pytorch-deep-learning) -> Materials for the Learn PyTorch for Deep Learning: Zero to Mastery course
* [Materials for the USGS "Deep Learning for Image Classification and Segmentation" CDI workshop, 2020](https://github.com/MLMondays/MLMONDAYS)
* [DL4RS](https://blesaux.github.io/teaching/DL4RS) -> Deep Learning for Remote Sensing tutorial by Bertrand Le Saux
