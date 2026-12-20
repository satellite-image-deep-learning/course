# Chapter sources

The JSON files here are filtered, reformatted extracts of the [techniques](https://github.com/satellite-image-deep-learning/techniques) README and reproducibility CSV, distributed under the accompanying Apache 2.0 [licence](LICENSE). Each file records the exact source commit, section, filter, line numbers and matched assessments.

Refresh a shortlist from a local techniques checkout using the command in the course README. The extractor reads committed files at HEAD. It retains unmatched bullets with empty assessments and multiple matches for review. Inspect changes before replacing a shortlist. Never automatically rewrite the published lesson from these records.

## Classification evidence

- [EuroSAT authors](https://github.com/phelber/EuroSAT) and [paper](https://doi.org/10.1109/JSTARS.2019.2918242) support the class count, sensor and task. The notebook checks the [RGB archive](https://zenodo.org/records/7711810) by SHA-256 before reading any images. The image licence is included with the chapter assets.
- classification.json contains three code references. The canturan10 example was selected for discussing how to reproduce a split. Its accuracy is not a course result. The other two have unclear training environments.
- [PyTorch tutorial](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html) covers feature extraction and fine-tuning. The course CNN trains from scratch.

## Initial six-epoch pilot record

On 2026-12-20, a fresh local CPU notebook run on Apple silicon took 35 seconds including download. Python 3.12.11, torch 2.16.0, torchvision 0.29.2, numpy 2.5.5 and matplotlib 3.11.2. The archive was about 90 MiB. The runner reported 767 MB maximum resident size. This is a local observation, not a Colab resource guarantee.

The initial model struggled with several classes. After adding batch normalization, the final evaluation reserved the last 30 shuffled filenames per class, disjoint from the development evaluation. The saved split.csv SHA-256 was cefe19ef1244757491902db893c6048c052b6fe467681ccca2ccc46feea91c11. The fixed sixth epoch reached 43.5% validation accuracy. Test accuracy was 41% versus 10% for the constant predictor. The revised experiment below supersedes those plots.

Independent review and a fresh Colab run are pending. Record reviewer time and any corrections before expanding to subsequent chapters.

## Longer RGB run

Using the same environment, split and batch size, train for 30 epochs with cosine decay from 0.003. Keep the earliest maximum validation accuracy. Epoch 18 reached 81% validation accuracy. The selected checkpoint classified 215 of 300 test images correctly, with 29 true Residential predictions and three false positives. The notebook ran in 54 seconds including data download with dependencies installed. The four figures are notebook outputs in cell order.

The previous results motivated the revision, so the original test split serves as a comparison. A separate CPU reload of the saved weights classified 216 of 300 additional tiles correctly. To reconstruct this supplementary check, exclude the lab split and the earlier development test tiles (positions 120 through 149 in each class after the notebook shuffle). Iterate over sorted class names, drawing 30 paths per class without replacement from the remaining sorted filenames with one NumPy default_rng(2026). No geographic independence is implied.

## Earlier EuroSAT100 pilot

- [EuroSAT100](https://github.com/torchgeo/torchgeo/blob/v0.10.1/torchgeo/datasets/eurosat.py) defines the band order, checksums and fixed 60/20/20 teaching split. [TorchGeo's data module](https://github.com/torchgeo/torchgeo/blob/v0.10.1/torchgeo/datamodules/eurosat.py) supplies per-band normalization. Use the paired TIFF inputs within this example. The original JPEG split belongs to a separate experiment.
- [Classification](https://github.com/torchgeo/torchgeo/blob/v0.10.1/torchgeo/tasks/classification.py) and [BaseTask](https://github.com/torchgeo/torchgeo/blob/v0.10.1/torchgeo/tasks/base.py) implement the model, cross entropy and AdamW optimizer. The [Lightning Trainer](https://lightning.ai/docs/pytorch/stable/common/trainer.html) manages the loops.
- [Sentinel-2 instrument](https://sentiwiki.copernicus.eu/web/s2-mission) documents the spectral bands. EuroSAT imagery credits and licence above apply to the false-colour figure too.

The initial three-epoch CPU run on 2026-12-20 took 71 seconds including data download with dependencies installed (Python 3.12.11, torch 2.16.0, torchgeo 0.10.1, lightning 2.6.6, timm 1.0.32). The three split files matched the SHA-256 values in EuroSAT100. For seeds 7, 42 and 123, RGB scored 3, 4 and 6 correct. The 13-band condition scored 10, 11 and 10 on the same 20 test images.

The revised 12-epoch runs used the same software versions, splits and seeds, selecting the minimum validation loss for each model. The full notebook took 95 seconds on CPU, including data download. RGB scored 7, 9 and 6 correct. The 13-band condition scored 10, 11 and 10. The two figures are notebook outputs in cell order. An independent Colab run remains pending.

## Matched multispectral experiment

Use the [TorchGeo EuroSAT archive](https://huggingface.co/datasets/torchgeo/eurosat/tree/1ce6f1bfb56db63fd91b6ecc466ea67f2509774c) and the [0.10.1 band definitions and checksum](https://github.com/torchgeo/torchgeo/blob/v0.10.1/torchgeo/datasets/eurosat.py). Rebuild the JPEG manifest from TIFF names and check its digest against the first lab before extraction. All 1,500 IDs and assignments matched the original CSV. These custom splits replace TorchGeo's default lists. The lab caches only the selected samples.

The CPU reference run used the same package versions as the earlier TorchGeo pilot. Seed 42, 12 epochs, batch size 50, minimum validation loss. RGB scored 208/300 and all bands scored 240/300. The paired run took 140.5 seconds after data preparation. The bands and paired figures are from this execution. CUDA defaults to three seeds. Colab and CUDA timings have not been verified.
