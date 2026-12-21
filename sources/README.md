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

## Building segmentation

- [LandCover.ai authors](https://landcover.ai.linuxpolska.com/) identify the sensor product, resolutions, class IDs and CC BY-NC-SA 4.0 licence. See [figure attribution](../images/segmentation/ATTRIBUTION.md). The [pre-chipped archive](https://huggingface.co/datasets/dragon7/LandCover.ai/tree/262c75fbbf77d107f0a8335e9eef1f6234481d08) has SHA-256 0edd6b7049d089519e63450e371037890b5e9552b1df056dbbddcc88770fd0da.
- The [U-Net paper](https://arxiv.org/abs/1505.04597) explains the encoder and decoder. The lab uses [TorchGeo's semantic segmentation task](https://github.com/torchgeo/torchgeo/blob/v0.10.1/torchgeo/tasks/segmentation.py) with a ResNet-18 encoder and [LandCoverAI](https://github.com/torchgeo/torchgeo/blob/v0.10.1/torchgeo/datasets/landcoverai.py) to read the image and mask pairs.
- Refresh segmentation.json with the extractor using section Segmentation and pattern `BuildingExtraction|building footprints|SpaceNet8\]`. The WHU experiment in BuildingExtraction has instructions and weights. HED-UNet has an unresolved holdout question. They are further reading only.
- The notebook uses a course-specific scene split with seed 42. The SHA-256 of building-split.csv is 6464d0aba351008b38858a5d8dc6a62b469bb161ca0003a40fbfd640aa64ccbc. The 576 IDs are unique and the selected photos are disjoint (29/6/6). Only the training sampler checks building coverage. Use the notebook's first two figures in cell order when refreshing the chapter.

The first run used 12 epochs with fixed learning rate and no flips. Validation IoU reached 51.83% and test IoU reached 41.03%. The revised run used paired horizontal and vertical flips, AdamW with cosine decay and 20 epochs. Validation IoU at epoch 18 reached 54.28%, so that checkpoint was retained. Reusing the test set for illustration gives 47.24% IoU, 66.18% precision and 62.28% recall. The second figure shows M-34-5-D-d-4-2_202 and M-33-20-D-d-3-3_311.

A supplementary check sampled 320 unused chips from those six test photographs with NumPy default_rng(2026), drawing without replacement from the sorted remaining IDs. Reloading building-unet.pt gave 45,187 true positives, 23,693 false positives and 26,659 false negatives (47.30% IoU). These chips share source photographs with the teaching set. The standalone predictor reproduced the notebook PNG byte for byte.

Local reference run on 2026-12-20 with the archive and encoder weights cached. Python 3.12.11, torch 2.16.0, torchgeo 0.10.1, lightning 2.6.6 and segmentation-models-pytorch 0.6.0. Training and selection took 482 seconds of the 517-second CPU run. Independent Colab verification pending.

## Building change detection

- [Chen and Shi](https://doi.org/10.3390/rs12101662) describe the change detection benchmark. The [project page](https://justchenhao.github.io/LEVIR/) describes the study area, time span and academic-only terms. The site uses synthetic illustrations. Keep original data, masks and executed plots out of the repository.
- [TorchGeo 0.10.1](https://github.com/torchgeo/torchgeo/blob/v0.10.1/torchgeo/datasets/levircd.py) specifies a pinned [LEVIR-CD mirror](https://huggingface.co/datasets/satellite-image-deep-learning/LEVIR-CD/tree/6a6bb0a5b389403d81c05e33bf08bc0b9e5f13a6) and checksums. The three archives matched the declared MD5 values. Use all 445/64/128 supplied pairs. Reproduce at 384 square with seed 42 and a frozen torchvision ResNet-18, not on the full-resolution benchmark grid.
- [Daudt, Le Saux and Boulch](https://arxiv.org/abs/1810.08462) motivate the shared-weight approach. The course decoder and feature caching scheme are independent teaching code. Refresh change-detection.json using section `Change detection` and filter `Tiny_model_4_CD|fully_convolutional_change_detection|ChangeFormer\]`. TinyCD documents processed splits. The original Siamese implementation lacks a pinned OSCD environment. The ChangeFormer entry flags validation on test data.

Reference CPU run on 2026-12-21 (Python 3.12.11, torch 2.16.0, torchvision 0.29.2, torchgeo 0.10.1, lightning 2.6.6). The baseline threshold of 0.40 scored 7.03% validation IoU. The best of 15 decoder epochs reached 51.68% validation IoU. Full-image test IoU was 7.14% and 52.18% respectively. Feature caching took 53 seconds, training 47 seconds and the notebook 210 seconds including evaluation with partial download caching. The standalone predictor reproduced the test_45 PNG byte for byte. Colab and independent review are pending.

To reproduce the supplementary alignment table, load the saved model, resize both dates to 384, shift only the later image right by 0, 2, 4 or 8 pixels, zero-fill the invalid columns and leave the label in place. Threshold logits at zero. Exclude the leftmost eight columns from all four evaluations and pool intersection and union over the entire test split. The (TP, FP, FN) counts are (638985, 276725, 305698), (616613, 311203, 328070), (562059, 413364, 382624) and (434495, 727437, 510188). No refitting was performed.

## Aircraft detection evidence

- [Cheng's dataset page](https://gcheng-nwpu.github.io/) and the archive readme specify research use only and request the three Cheng references in the chapter. [TorchGeo VHR10](https://github.com/torchgeo/torchgeo/blob/v0.10.1/torchgeo/datasets/vhr10.py) documents resolution, categories and the two Su papers for the instance data. Its pinned archive and JSON hashes start with 3e8c0299 and dde27d93. The code reads rectangles from the latter. No imagery or labels are redistributed.
- [TorchGeo ObjectDetection](https://github.com/torchgeo/torchgeo/blob/v0.10.1/torchgeo/tasks/detection.py) constructs torchvision Faster R-CNN and disables input scaling and normalisation. [Torchvision NMS](https://docs.pytorch.org/vision/stable/generated/torchvision.ops.nms.html) specifies the strict suppression comparison. The lab changes only final NMS in the validation experiment.
- The [techniques shortlist](object-detection.json) points to two aircraft implementations. [Airbus training example](https://github.com/miko7879/pytorch-remote-sensing/tree/ccc28ba70ee5d7ca12ef6463fb66b0281bae58fc) uses another dataset. Neither project establishes a comparable test split and scoring protocol.
- [RF-DETR matching](https://github.com/roboflow/rf-detr/blob/9c43fe2783937b36d4d8e1d33e45b69ae1be06b3/src/rfdetr/models/matcher.py) assigns targets within each query group. [Postprocessing](https://github.com/roboflow/rf-detr/blob/9c43fe2783937b36d4d8e1d33e45b69ae1be06b3/src/rfdetr/models/postprocess.py) selects top scores and scales boxes without NMS. This is a reading suggestion only.

On 2026-12-21 the notebook completed locally in 92.7 s on Apple silicon CPU with four PyTorch threads, a fresh data directory, installed packages and cached COCO weights. Python 3.12.11, torch 2.16.0, torchvision 0.29.2, TorchGeo 0.10.1, Lightning 2.6.6, pycocotools 2.0.11, matplotlib 3.11.2. Seed 42, SHA-256 of split and filename rows 7ade487b8e3f63894065c13d0645d3d8e14540397796f5c78aab41657ab49b11. The 80/20/20 images contain 552/117/88 aircraft. Four epochs at 384 pixels, AdamW at 0.0001, batch size four. Validation selected 0.70 from 0.1, 0.3, 0.5, 0.7 and 0.9. At match IoU ≥ 0.50, final NMS at 0.50 reduced validation false alarms from 537 to 6 with 109 matches in both runs. Test counts were 79 hits, 17 false alarms and 9 misses. AI-assisted draft and implementation. Independent fresh Colab verification pending.
