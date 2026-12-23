# Running the course notebooks

[Choose a question](https://satellite-image-deep-learning.github.io/course/#course-guide) and use the Colab button in the chapter. Each lab stands alone. You can also read the chapter and inspect its results without a runtime.

- **First training run** — [Classification](classification.ipynb) uses a CPU, plain PyTorch and a 95 MB download. Look for the confusion matrix and inspect two mistakes.
- **Comparing bands** — [TorchGeo and Lightning](classification-torchgeo.ipynb) downloads 2.07 GB. Compare RGB and 13-band inputs on the same tiles.
- **First map** — [Prediction](prediction.ipynb) uses saved predictions by default. Download about 8 MB plus packages and check the field boundaries across tile joins. You can also [open the finished map](https://satellite-image-deep-learning.github.io/course/prediction.html#rustgis).

## In Colab

1. Start a fresh runtime for each notebook. Choose the hardware recommended in the chapter before installing packages.
2. Run the cells in order, including the installation cell. Allow extra disk space for unpacking data, weights and outputs. Download size and working memory are different requirements.
3. Compare your plots and metrics with the chapter. Check that the data split and CPU or GPU settings match. Training varies between runs.
4. Save a copy of your edits and download any maps, weights or figures you want before deleting the runtime. Check the chapter’s reuse terms before sharing them.

## Locally

From the repository root, start with a fresh Python 3.12 environment per lab. For example, on macOS or Linux run the following for classification.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install ipykernel nbconvert
jupyter nbconvert --execute --to notebook --ExecutePreprocessor.timeout=1500 notebooks/classification.ipynb
```

See the [individual setup instructions](../README.md#run-the-classification-labs) for packages such as CPU PyTorch and torchvision. Keep executed copies, data and weights local.

## How long should I allow?

These are elapsed times for [one GitHub Actions run on Ubuntu CPUs](https://github.com/satellite-image-deep-learning/course/actions/runs/51373426616), including setup and downloads, before the lorry example was added. Use them to compare workloads. Colab hardware, network speeds and dataset choices can change the timings substantially. For example, super-resolution uses eight scenes on CPU and 62 on CUDA.

| Chapter | Notebook | CPU job |
|---|---|---:|
| 1 | [classification](classification.ipynb) | 2m 15s |
| 1 | [classification-torchgeo](classification-torchgeo.ipynb) | 3m 35s |
| 2 | [segmentation](segmentation.ipynb) | 10m 27s |
| 3 | [change-detection](change-detection.ipynb) | 4m 43s |
| 4 | [object-detection](object-detection.ipynb) | 2m 47s |
| 4 | [rotated-boxes](rotated-boxes.ipynb) | 1m 13s |
| 5 | [instance-segmentation](instance-segmentation.ipynb) | 9m 30s |
| 6 | [regression](regression.ipynb) | 4m 50s |
| 7 | [time-series](time-series.ipynb) | 9m 28s |
| 8 | [foundation-models](foundation-models.ipynb) | 3m 54s |
| 9 | [active-learning](active-learning.ipynb) | 3m 09s |
| 10 | [vision-language-models](vision-language-models.ipynb) | 3m 10s |
| 11 | [sar](sar.ipynb) | 7m 32s |
| 12 | [data-fusion](data-fusion.ipynb) | 16m 06s |
| 13 | [clouds](clouds.ipynb) | 5m 39s |
| 14 | [cloud-removal](cloud-removal.ipynb) | 1m 14s |
| 15 | [super-resolution](super-resolution.ipynb) | 6m 53s |
| 16 | [dataset-creation](dataset-creation.ipynb) | 0m 56s |
| 17 | [image-preprocessing](image-preprocessing.ipynb) | 0m 58s |
| 18 | [image-registration](image-registration.ipynb) | 1m 26s |
| 19 | [augmentation](augmentation.ipynb) | 20m 55s |
| 20 | [prediction](prediction.ipynb) | 1m 09s |
| 21 | [uncertainty](uncertainty.ipynb) | 2m 55s |

## Help verify a lab

Independent Colab checks are welcome. Try classification, the TorchGeo comparison or augmentation in a fresh runtime. [Report your results](https://github.com/satellite-image-deep-learning/course/issues) with the notebook revision, hardware, elapsed time, any installation problems and one observed result. Remove credentials and private paths. We record Colab checks separately from [local runs](../sources/README.md) and automated tests.
