# Vision-language model figures

Contains modified Copernicus Sentinel data. EuroSAT RGB imagery and labels by Patrick Helber, Benjamin Bischke, Andreas Dengel and Damian Borth, [Zenodo release](https://zenodo.org/records/7711810), [MIT licence and copyright notice](../classification/EuroSAT-LICENSE.txt).

The [notebook](../../notebooks/vision-language-models.ipynb) selects and enlarges original Sentinel-2 RGB tiles, adds labels and ranks them by cosine similarity. It uses [OpenAI CLIP](https://huggingface.co/timm/vit_base_patch32_clip_224.openai) and [RemoteCLIP](https://huggingface.co/chendelong/RemoteCLIP). The course distributes the figures and code. The notebook obtains the weights directly from their publishers.

- `river.png`, `name.png`, `highway.png` and `residential.png` show the first five RemoteCLIP results for each printed query.
- `comparison.png` shows both models for the same satellite image prompt.
- `matches.png` counts matching EuroSAT labels in the first ten results for each model and prompt.

The lab writes the ordered filenames and scores for every illustrated search to `search-results/top10.csv`. See the [run notes](../../sources/README.md#vision-language-models-evidence) for revisions and evaluation limits.
