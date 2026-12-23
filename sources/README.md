# Chapter sources

The techniques shortlists here are filtered, reformatted extracts of the [techniques](https://github.com/satellite-image-deep-learning/techniques) README and reproducibility CSV, distributed under the accompanying Apache 2.0 [licence](LICENSE). Each file records the exact source commit, section, filter, line numbers and matched assessments.

Refresh a shortlist from a local techniques checkout using the command in the course README. The extractor reads committed files at HEAD. It retains unmatched bullets with empty assessments and multiple matches for review. Inspect changes before replacing a shortlist. Never automatically rewrite the published lesson from these records.

## Release checks, 23 December 2026

We ran the four changed notebooks with nbconvert in separate Python 3.12.11 environments on an Apple M1 Pro CPU. We installed the notebook runner and each lab’s dependencies, leaving Matplotlib to the install cells for the three repaired labs. All used NumPy 2.5.5 and Matplotlib 3.11.2. The PyTorch labs used torch 2.16.0 and torchvision 0.29.2. Times include notebook execution, installation cells and imagery downloads. They exclude environment creation. We reused cached model weights where available.

| Lab | Inputs and versions | Observed result |
|---|---|---|
| Clouds, 8m 09s | CloudSEN12+ 256 train, 64 validation and 128 test scenes. Lightning 2.6.6, segmentation-models-pytorch 0.6.0, Rasterio 1.5.2. | Epoch 8 selected. Test cloud F1 0.838 and shadow F1 0.544 for the course model. |
| Dataset creation, 1m 31s | Folsom Lake and the three airport examples. Rasterio 1.5.2, Shapely 2.2.0. | All 3,600 lake pixels survived the round trip. The combined split held out the June 2024 San Luis and Millerton scenes. |
| Prediction, 2m 27s | Saved NWPU validation and test predictions (20 images each) and Luxembourg g0_00001_7. Rasterio 1.5.2, scikit-image 0.26.0, Shapely 2.2.0. | 29 fields, 12 at the edge. All 65,536 pixels survived the round trip. |
| Rotated boxes (previous ship example), 2m 22s | Four NAIP crops for illustration, no training. RF-DETR 1.13.2, supervision 0.34.2, Shapely 2.2.0. | Long Beach area reduction 57.3%. Hayward label IoU 0.672 upright and 0.630 rotated. |

The [notebook guide](../notebooks/README.md) lists earlier Ubuntu CPU jobs including setup. Independent Colab checks remain open. AI assisted with code, text, figures and tests.

## Course sharing image

The [course preview](../images/course-preview.jpg) uses four public-domain USDA Farm Service Agency [NAIP](https://developers.google.com/earth-engine/datasets/catalog/USDA_NAIP_DOQQ#terms-of-use) RGB windows from [Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/dataset/naip). Each uses bands 1–3 at 60 cm. Coordinates below are zero-based pixel offsets from the source image’s upper left. The labels describe the scenes for illustration. They are not model predictions or EuroSAT labels.

| Scene | 2024 NAIP item | Column | Row | Side in pixels |
|---|---|---:|---:|---:|
| Cropland | `ca_m_3612119_se_10_060_20240530` | 6588 | 8532 | 1600 |
| Residential | `ca_m_3812137_se_10_060_20240626` | 1023 | 3951 | 640 |
| Lake | `ca_m_3812008_nw_10_060_20240812` | 2914 | 8404 | 1280 |
| Forest | `ca_m_3912047_se_10_060_20240812` | 1244 | 9795 | 640 |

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

- [Chen and Shi](https://doi.org/10.3390/rs12101662) describe the change detection benchmark. The [project page](https://justchenhao.github.io/LEVIR/) describes the study area, time span and academic-only terms. Keep LEVIR-CD imagery, annotations and executed plots out of the repository. The two diagrams are synthetic. The photographs below use separate NAIP imagery.
- [TorchGeo 0.10.1](https://github.com/torchgeo/torchgeo/blob/v0.10.1/torchgeo/datasets/levircd.py) specifies a pinned [LEVIR-CD mirror](https://huggingface.co/datasets/satellite-image-deep-learning/LEVIR-CD/tree/6a6bb0a5b389403d81c05e33bf08bc0b9e5f13a6) and checksums. The three archives matched the declared MD5 values. Use all 445/64/128 supplied pairs. Reproduce at 384 square with seed 42 and a frozen torchvision ResNet-18, not on the full-resolution benchmark grid.
- [Daudt, Le Saux and Boulch](https://arxiv.org/abs/1810.08462) motivate the shared-weight approach. The course decoder and feature caching scheme are independent teaching code. Refresh change-detection.json using section `Change detection` and filter `Tiny_model_4_CD|fully_convolutional_change_detection|ChangeFormer\]`. TinyCD documents processed splits. The original Siamese implementation lacks a pinned OSCD environment. The ChangeFormer entry flags validation on test data.

Reference CPU run on 2026-12-21 (Python 3.12.11, torch 2.16.0, torchvision 0.29.2, torchgeo 0.10.1, lightning 2.6.6). The baseline threshold of 0.40 scored 7.03% validation IoU. The best of 15 decoder epochs reached 51.68% validation IoU. Full-image test IoU was 7.14% and 52.18% respectively. Feature caching took 53 seconds, training 47 seconds and the notebook 210 seconds including evaluation with partial download caching. The standalone predictor reproduced the test_45 PNG byte for byte. Colab and independent review are pending.

To reproduce the supplementary alignment table, load the saved model, resize both dates to 384, shift only the later image right by 0, 2, 4 or 8 pixels, zero-fill the invalid columns and leave the label in place. Threshold logits at zero. Exclude the leftmost eight columns from all four evaluations and pool intersection and union over the entire test split. The (TP, FP, FN) counts are (638985, 276725, 305698), (616613, 311203, 328070), (562059, 413364, 382624) and (434495, 727437, 510188). No refitting was performed.

### Folsom change example

The two figures use [USDA Farm Service Agency NAIP](https://planetarycomputer.microsoft.com/dataset/naip) imagery near Folsom, California. See the [NAIP terms](https://developers.google.com/earth-engine/datasets/catalog/USDA_NAIP_DOQQ#terms-of-use). Read RGB bands 1–3 from these Microsoft Planetary Computer items. Offsets are zero-based, measured from the top left of each source raster.

| Acquisition | NAIP item | Column | Row |
|---|---|---:|---:|
| 14 July 2018 | `ca_m_3812124_sw_10_060_20180714_20190210` | 5395 | 6162 |
| 14 June 2024 | `ca_m_3812124_sw_10_060_20240614` | 5475 | 6242 |

Both 853 × 853 windows have the same upper-left corner (666159.0, 4280338.8) in EPSG:26910 and a 0.6 m pixel size. Their source origins differ by 80 pixels in each direction. Both windows passed the valid-data check. Each spans 511.8 m, close to the 512 m training extent.

On 2026-12-22 we ran the [change detection notebook](../notebooks/change-detection.ipynb) functions on CPU using the reference checkpoint above, with no further training. Stack the two RGB arrays in date order, call `resize_pair` once on the whole pair, then use `difference(pair) > 0.40` and `predict(pair[None])[0] > 0.5`. The full 384 × 384 masks flag 1,512 and 9,162 pixels respectively. Reversing the dates gave the same model scores within PyTorch’s default `allclose` tolerances.

The close-ups use rows `112:256` and columns `0:144` (established street) or `220:364` (new street) on that working grid. The RGB and model counts are 362 and 0 in the first crop, 226 and 2,972 in the second. We chose these views to illustrate different behaviours. There are no reference labels for this example. Codex assisted with sourcing, plotting and verification.

## Aircraft detection evidence

- [Cheng's dataset page](https://gcheng-nwpu.github.io/) and the archive readme specify research use only and request the three Cheng references in the chapter. [TorchGeo VHR10](https://github.com/torchgeo/torchgeo/blob/v0.10.1/torchgeo/datasets/vhr10.py) documents resolution, categories and the two Su papers for the instance data. Its pinned archive and JSON hashes start with 3e8c0299 and dde27d93. The code reads rectangles from the latter. No imagery or labels are redistributed.
- [TorchGeo ObjectDetection](https://github.com/torchgeo/torchgeo/blob/v0.10.1/torchgeo/tasks/detection.py) constructs torchvision Faster R-CNN and disables input scaling and normalisation. [Torchvision NMS](https://docs.pytorch.org/vision/stable/generated/torchvision.ops.nms.html) specifies the strict suppression comparison. The lab changes only final NMS in the validation experiment.
- The [techniques shortlist](object-detection.json) points to two aircraft implementations. [Airbus training example](https://github.com/miko7879/pytorch-remote-sensing/tree/ccc28ba70ee5d7ca12ef6463fb66b0281bae58fc) uses another dataset. Neither project establishes a comparable test split and scoring protocol.
- [RF-DETR matching](https://github.com/roboflow/rf-detr/blob/9c43fe2783937b36d4d8e1d33e45b69ae1be06b3/src/rfdetr/models/matcher.py) assigns targets within each query group. [Postprocessing](https://github.com/roboflow/rf-detr/blob/9c43fe2783937b36d4d8e1d33e45b69ae1be06b3/src/rfdetr/models/postprocess.py) selects top scores and scales boxes without NMS. The companion lab uses the released segmentation model described below.

On 2026-12-21 the notebook completed locally in 92.7 s on Apple silicon CPU with four PyTorch threads, a fresh data directory, installed packages and cached COCO weights. Python 3.12.11, torch 2.16.0, torchvision 0.29.2, TorchGeo 0.10.1, Lightning 2.6.6, pycocotools 2.0.11, matplotlib 3.11.2. Seed 42, SHA-256 of split and filename rows 7ade487b8e3f63894065c13d0645d3d8e14540397796f5c78aab41657ab49b11. The 80/20/20 images contain 552/117/88 aircraft. Four epochs at 384 pixels, AdamW at 0.0001, batch size four. Validation selected 0.70 from 0.1, 0.3, 0.5, 0.7 and 0.9. At match IoU ≥ 0.50, final NMS at 0.50 reduced validation false alarms from 537 to 6 with 109 matches in both runs. Test counts were 79 hits, 17 false alarms and 9 misses. AI-assisted draft and implementation. Independent fresh Colab verification pending.

### Hayward aircraft figures

The airport view comes from [USDA Farm Service Agency NAIP imagery](https://planetarycomputer.microsoft.com/dataset/naip) dated 20 May 2024. See the [NAIP terms](https://developers.google.com/earth-engine/datasets/catalog/USDA_NAIP_DOQQ#terms-of-use). Read bands 1–3 of item `ca_m_3712224_sw_10_060_20240520` at column 1133, row 6129, width and height 320 pixels. This 192 m square at Hayward in California includes the smaller annotation example in the dataset creation lab. The RGB values and grid were checked against the source. The four aircraft are a visual estimate. This scene is outside the NWPU VHR-10 splits.

For the 2026-12-22 CPU check, the notebook's resize, normalisation, model and prediction code used the saved reference weights. The detector sees the full 384 × 384 image. At a fixed score cutoff of 0.70, changing only `model.roi_heads.nms_thresh` to 1.00, 0.50 and 0.25 gave 44, 5 and 4 boxes respectively. Display the region from (137, 145) to (251, 250) on the detector grid after prediction to see 14, 2 and 1 boxes. The two survivors at 0.50 have scores 0.9901 and 0.8383 and IoU 0.2726. Applying torchvision NMS to the first set confirmed the survivor indices at both thresholds.

On the original validation split, the saved weights reproduced both NMS rows. At 0.50 in validation scene 6, all 12 predictions matched. A supplementary check at NMS 0.25 with score cutoff 0.70 and matching IoU 0.50 gave 109 hits, 3 false alarms and 8 misses in the 20 validation images (F1 0.952). The test split was not used to tune this setting. Codex assisted with the figures, inference checks and text.

### Rotated box evidence

- The [Dutch motorway image](../images/object-detection/ATTRIBUTION.md) is pinned at course commit `fb29f6a5fd0e4f72be0f04b18c69f25b92ea5ffa`. We tried buses and lorries and chose the 448 × 448 window and 0.40 cutoff after inspecting the masks. Larger windows sometimes included shadows. This example demonstrates geometry with no training or test split.
- On 23 December 2026 the revised lab took 23 seconds on an Apple M1 Pro CPU with cached weights and installed packages. Python 3.12.11, RF-DETR 1.13.2, PyTorch 2.16.0, torchvision 0.29.2, supervision 0.34.2, NumPy 2.5.5, Shapely 2.2.0 and Matplotlib 3.11.2. From left to right the lorries scored 0.480 and 0.472. The masks had 6,857 and 6,855 pixels. Upright areas were 19,928 and 21,168 square pixels, with rotated areas of 7,666 and 8,253. Between-vehicle IoU fell from 0.082 to zero. The notebook saves `lorries-rotated.png`. AI assisted with code, writing and figures. Independent Colab verification remains pending.
- The [RF-DETR paper](https://arxiv.org/abs/2511.09554) describes the model family. The [Nano segmentation configuration](https://github.com/roboflow/rf-detr/blob/1.13.2/src/rfdetr/config.py) uses a 312-pixel square input. The [inference implementation](https://github.com/roboflow/rf-detr/blob/1.13.2/src/rfdetr/_prediction/core.py) returns instance masks and class names. The [weight registry](https://github.com/roboflow/rf-detr/blob/1.13.2/src/rfdetr/assets/model_weights.py) identifies the COCO checkpoint. The lab downloads the Apache 2.0 Nano weights (134,545,398 bytes, SHA-256 `a44613a4ecd6b5ba61a62002c600b0b6cb7a9da2936a45317ec4b62c635fb99b`). No weights are redistributed.
- All three 112 × 112 RGB crops come from the [USDA NAIP annotation bundle](../images/dataset-creation/ATTRIBUTION.md) at course commit `717aea5809d852ec2831c0480937f5efde6ea22d`. The notebook checks the ZIP digest. The three sites are demonstrations only. No training, split selection or comparison with Faster R-CNN was performed.
- [Shapely’s minimum rotated rectangle](https://shapely.readthedocs.io/en/stable/reference/shapely.minimum_rotated_rectangle.html) minimises enclosing area. Both fits use the corners of all foreground pixels in one predicted instance. The upright fit is calculated independently of the network’s box output. The gold reference uses the pixel measurements in the ZIP README. Reprojecting the Hayward GeoJSON into the GeoTIFF grid reproduced the reference within 0.001 pixels. A separate check polygonised the mask with Rasterio and reproduced both areas and overlaps.
- [RF-DETR PR #921](https://github.com/roboflow/rf-detr/pull/921) proposes direct angle prediction. The [author’s DOTA example](https://github.com/roboflow/rf-detr/pull/921#issuecomment-5013908180) illustrates that approach. As of 2026-12-22 the PR was open and we found no corresponding checkpoint in the release or PR. Section 6 uses the [proposed output format](https://github.com/roboflow/rf-detr/blob/6fb5051c9c1c57c7cf4f0b88a8bbf4389de42a8d/src/rfdetr/models/postprocess.py) and [first-edge angle convention](https://github.com/roboflow/rf-detr/blob/6fb5051c9c1c57c7cf4f0b88a8bbf4389de42a8d/src/rfdetr/utilities/rotated_box_ops.py) for the mask-derived box. Both corner orders decoded to the same polygon (IoU 1). We did not run the proposed head.

On 2026-12-22 the notebook ran in 129 seconds on an Apple M1 Pro CPU with four PyTorch threads, Python 3.12.11, torch 2.16.0, torchvision 0.29.2, rfdetr 1.13.2, supervision 0.34.2, NumPy 2.5.5, Shapely 2.2.0 and matplotlib 3.11.2. This includes the install cell and a fresh download of the weights and imagery. The environment already contained PyTorch, torchvision, matplotlib, nbconvert and ipykernel. A second run with cached weights and installed packages took 33 seconds.

At a score cutoff of 0.50, Hayward and Santa Barbara each had one airplane mask (726 and 655 pixels respectively). Livermore had none. The upright and rotated areas were 2,058 and 1,838.4 square pixels at Hayward and 2,090 and 1,852.0 at Santa Barbara. Hayward polygon IoU against the illustrative RustGIS label fell from 0.672 to 0.630. Adding pixel (column 22, row 25) increased the rotated area by 61.0%. Copy the notebook’s `hayward-rotated.png` into `images/object-detection/` to reproduce the figure. Codex assisted with code, prose and checks. Independent Colab review is pending.

## Field instance segmentation evidence

- [Kerner et al.](https://arxiv.org/abs/2409.16252) describe multitemporal field delineation and separate semantic and instance evaluation. [FTW baseline code](https://github.com/fieldsoftheworld/ftw-baselines) documents the four bands per date. The course uses a smaller encoder, watershed and a tile-level scoring rule. Its scores are not benchmark reproductions.
- [Luxembourg provider and licence](https://source.coop/kerner-lab/fields-of-the-world-luxembourg) identify ASTA and CC0 1.0. [Figure credits](../images/instance-segmentation/ATTRIBUTION.md) cover the modified Copernicus imagery. The [country archive](https://data.source.coop/kerner-lab/fields-of-the-world-archive/luxembourg.zip) is 668,857,280 bytes. Its MD5 matches TorchGeo's 5a8357eae364cca836b87827b3c6a3d3. The archive configuration gives June to August 2022 for window B and September to November 2022 for A. GeoTIFF descriptions give B04, B03, B02, B08. The [TorchGeo 0.10.1 loader](https://github.com/torchgeo/torchgeo/blob/v0.10.1/torchgeo/datasets/ftw.py) concatenates B then A.
- Checked all 808 tiles. Positive instance pixels equal class 1 in every tile. The train, validation and test masks contain 21,673, 2,705 and 2,994 distinct positive IDs respectively. Counting each ID once per tile gives 28,437, 3,334 and 3,621. Intersection of the full training and test ID sets gives 472, training and validation 395, validation and test 40. These figures describe the supplied rasters before CPU cropping.
- [Watershed documentation](https://scikit-image.org/docs/stable/auto_examples/segmentation/plot_watershed.html) describes marker growth. [Rasterio features](https://rasterio.readthedocs.io/en/stable/topics/features.html) covers polygonisation and rasterisation. The lab checks an exact raster round trip for the exported tile.
- The [techniques shortlist](instance-segmentation.json) includes [PRUE](https://github.com/fieldsoftheworld/ftw-prue) for model and training choices, [Fields of the Planet](https://github.com/taylor-geospatial/fields-of-the-planet) for finer-resolution work and [transfer field delineation](https://github.com/kerner-lab/transfer-field-delineation) for geographic transfer. None supplied an evaluated checkpoint for this lesson.

The CPU manifest SHA-256 is 293c05660adf639914e3770d3ad187243f3ff8881bc59b47f4801ee3181b7fc5. The full training manifest is b30ccc4b51aced17dbcfe13177df0c82ad023cd3b733549621247382dcd309ae. Both use seed 42. The label illustration uses training tile g0_00010_13. The export uses test tile g0_00001_7. Neither was chosen by performance.

On 2026-12-21 the local Apple silicon CPU notebook run took 455.44 seconds with four PyTorch threads, extracted data and cached encoder weights. Python 3.12.11, torch 2.16.0, TorchGeo 0.10.1, Lightning 2.6.6, segmentation-models-pytorch 0.6.0, NumPy 2.5.5, Rasterio 1.5.2, scikit-image 0.26.0, SciPy 1.18.1 and PyArrow 27.0.0. CPU training used 320 central 160 × 160 crops in batches of 16. The lowest validation loss was at epoch eight. On the 81 full validation tiles, marker thresholds 0.50, 0.65 and 0.80 gave instance F1 of 0.331, 0.437 and 0.384. At 0.65 the 84 full test tiles gave 1,368 matches from 3,075 predictions against 3,621 tile-local labels, field IoU 0.813 and instance F1 0.409. The first tile exported 26 features and passed the raster round trip. AI-assisted drafting and implementation. The full 643-tile, 12-epoch CUDA configuration has not been timed or independently reviewed in Colab.

## Time series evidence

- [PASTIS](https://arxiv.org/abs/2107.07933) introduces U-TAE and the benchmark. [PASTIS-R](https://arxiv.org/abs/2112.07558) adds radar. The [authors’ benchmark](https://github.com/VSainteuf/pastis-benchmark) documents the full dataset. The [TorchGeo subset](https://huggingface.co/datasets/torchgeo/PASTIS-R-100/tree/acd0180e834e40934b79c0121f606d4f8ca3299d) contains the first 100 series. [TorchGeo 0.10.1](https://github.com/torchgeo/torchgeo/blob/v0.10.1/torchgeo/datasets/pastis.py) specifies band order, class names and MD5 6b4a428bd27cdbc2abda44973ba42892 for the 2,038,579,777-byte archive. See [figure credits](../images/time-series/ATTRIBUTION.md).
- The [techniques shortlist](time-series.json) includes a crop mask for Togo and both PASTIS repositories. [Togo](https://github.com/nasaharvest/togo-crop-mask) is a pixel-level application with different labels. The Panoptic U-TAE + PaPs reproduction assessment does not verify this course’s semantic experiment.
- [Reference training code](https://github.com/VSainteuf/utae-paps/blob/987874e27a98bb399277f2d55eb010744d26f881/train_semantic.py) specifies the rotating folds. We use configuration one. [U-TAE code](https://github.com/VSainteuf/utae-paps/blob/987874e27a98bb399277f2d55eb010744d26f881/src/backbones/utae.py) implements multiscale feature aggregation. The notebook checks the pinned source ZIP using SHA-256 before importing it. The full upstream environment is unnecessary. A separate check of [Fold_1 published weights](https://zenodo.org/records/5172293) found that torch 2.16.0 rejects the legacy checkpoint with weights_only=True. The lab trains all weights itself.
- Metadata inspection confirmed every record is in t30uxv with an identical 43-date calendar. The SHA-256 of the ordered ID list printed by the lab is 0a8a34f6f052da24e59f67b5f39c07b18161062bfb917db3245e546559f551e9. The first training patch is 10000 and first test patch 10003. Dates were chosen manually after inspecting brightness and invalid reflectances on training patches. An earlier pilot used a cloudier snapshot and smaller CPU encoder. The final comparison fixes 16 July and shared temporal inputs before scoring on the held-out test patches.

On 2026-12-21 the local Apple silicon CPU notebook run took 234.05 seconds with four PyTorch threads, packages installed, extracted data and cached U-TAE source. Python 3.12.11, torch 2.16.0, TorchGeo 0.10.1, Lightning 2.6.6, NumPy 2.5.5 and matplotlib 3.11.2. Seed 42. The July MLP and LSTM sampled up to 1,024 non-void training pixels per patch. The U-TAE run used two random 48 × 48 crops per patch per epoch. Best validation loss at epochs 19, 18 and 30 respectively. Fit times were 5.0, 31.7 and 167.1 seconds. Crop mean IoU was 0.354, 0.490 and 0.511 on the same 25 full test patches. The 64 × 64 GPU training path has not been timed in Colab. AI-assisted code and text, independent review pending.

## Canopy height evidence

[Regression resource shortlist](regression.json) records the techniques revision. Recreate with `python tools/extract_resources.py ../techniques Regression 'HighResCanopyHeight|GEDI-BDL|TREASURE-NET'`. The course experiment follows the [paper](https://arxiv.org/abs/2407.09392) and [upstream preprocessing](https://github.com/fajwel/Open-Canopy/tree/c511ce99f775530961c19995ec613d9284f410f6/src/preprocessing) for target interpretation. See prepare_lidar_config.yaml, prepare_lidar.py, chm.py and lidarhd.py for nearest ground subtraction, quantile 1, interpolation, nonnegative decimetre storage and modal classification.

[Open-Canopy snapshot](https://huggingface.co/datasets/AI4Forest/Open-Canopy/tree/561aa17069c338325b8982ebf1479d88fc2217b2) by Fogel et al., SPOT 6/7 via DINAMIS and IGN LiDAR HD, France, [Open Licence 2.0](https://github.com/etalab/licence-ouverte). Use the original canopy_height/2022 rasters for scene 20220615372837, optical date 15 June 2022, lidar dates 10 May to 11 June 2022. Read band four as NIR regardless of alpha metadata. Exclude all-zero optical pixels and lidar classes outside 2–5. This exercise includes ground, uses one acquisition and does not reproduce the paper's benchmark.

### Window selection

[Manifest](open-canopy.json) lists zero-based 256-pixel block coordinates (column, row) and layer byte ranges (start inclusive, end exclusive, SHA-256). The notebook pins the manifest by commit and hash.

1. Filter canopy_height/geometries.geojson to the scene. For each of the first 155 columns and 160 rows of complete optical blocks, check all intersecting 1 km cells. Keep only blocks completely inside one split (train, val or test). Skip missing cells and buffers. Remove training blocks touching any eligible validation block, including corners.
2. Use one Python random.Random(42) instance. For train, val and test in that order, shuffle each sorted list of eligible coordinate pairs. Accept an eastward strip beginning at the candidate if every block remains available. Remove accepted blocks. Use lengths 8, 2 and 8 respectively until reaching 512, 128 and 128 patches. Strips reduce fragmented transfers and produce correlated samples.
3. The optical origin is (588600, 6349200) in EPSG:2154. Lidar starts at (588600, 6349201). Both grids are north up with 1.5 m spacing. Nearest centre lookup requires the same column and one additional row south, so include the next lidar block row too.
4. Retain TIFF headers and merge nearby compressed tile ranges using TIFF block offsets and sizes. The manifest covers 143 optical ranges (153,663,706 bytes), 165 height ranges (137,179,293 bytes) and the 90,084,444-byte class file. Always read the listed windows only. The partial rasters have unfilled areas.

### Reproduction

Local CPU, Python 3.12, torch 2.16.0, TorchGeo 0.10.1, Lightning 2.6.6 and Rasterio 1.5.2. Full executed notebook took 190 s with cached data and weights. Seed 42, eight epochs, batch size 16, AdamW, 128-pixel crops. Best validation MAE was 2.083 m at epoch 5 for the MLP and 1.582 m at epoch 7 for U-Net. Validation averages batch losses on centre crops. Test metrics pool all valid pixels across full patches. Training had 22,214,926 of 32,898,074 valid pixels below 2 m. Test MAEs were 6.024, 2.627 and 2.021 m for the median, MLP and U-Net.

The map example uses test index 4 (102, 29) for visual contrast, with a transect along row 128. Both GeoTIFFs passed round-trip checks for values, validity, grid and CRS. Reusing the U-Net weights on just this optical patch reproduced all 65,184 valid predictions. Colab GPU timings and independent review are pending. Text, figures and code used AI assistance.

## Foundation model evidence

Recreate [the shortlist](foundation-models.json) with `python tools/extract_resources.py ../techniques 'Crop classification' 'Benchmarking GeoFMs'`. The [agriculture benchmark](https://github.com/Sanmay-Das/Benchmarking-GeoFMs-for-Agriculture-Applications) motivates comparison across geographies. The lab uses the following primary sources directly.

- [Team OlmoEarth v1.2 report](https://allenai.org/papers/olmoearth-v1-2), sections 2.1–2.2, describes masked and contrastive training, auxiliary maps and the single Sentinel-2 band group. [Ai2 checkpoint and configuration](https://huggingface.co/allenai/OlmoEarth-v1_2-Tiny/tree/12a9fdbfeff905d7e147e7497f9f7a95c518eefc) specify the 192-dimensional output and grouped bands. We counted 12,464,752 encoder parameters. The checkpoint file is 107,394,275 bytes.
- [Ai2 inference example](https://github.com/allenai/olmoearth_pretrain/blob/340df0abfc67a911fdc7894c6789797866a955bc/docs/Inference-Quickstart.md) supports the channel layout, normalisation, dates and feature extraction. We adapted the visibility mask from three groups in v1 to one in v1.2. [PASTIS adapter](https://github.com/allenai/olmoearth_pretrain/blob/340df0abfc67a911fdc7894c6789797866a955bc/olmoearth_pretrain/evals/datasets/pastis_processor.py) supports substituting B02 for B01 and B8A for B09. Our input order after substitution is 0, 1, 2, 6, 3, 4, 5, 7, 8, 9, 0, 7 in zero-based TorchGeo channel indices.
- [TorchGeo PASTIS100 snapshot](https://huggingface.co/datasets/torchgeo/PASTIS-R-100/tree/acd0180e834e40934b79c0121f606d4f8ca3299d) supplies the archive, dates, instance IDs, labels and folds. See [time series evidence](#time-series-evidence) for background. The first six named crops have at least 50 eligible training examples each. Filters require a positive local instance ID, a single class code 1–6 and at least 16 pixels. The selection assumes boundaries and known crop strata. This is a tutorial subset, not a geographic benchmark.
- See [credits and licences](../images/foundation-models/ATTRIBUTION.md). The model, feature cache and source imagery are outside Git. Respect and pass on Section 2 restrictions for all OlmoEarth derivatives.

### Execution and interpretation

Python 3.12, torch 2.16.0, torchgeo 0.10.1, olmoearth-pretrain 0.1.3, scikit-learn 1.10.0. The [inference package](https://pypi.org/project/olmoearth-pretrain/0.1.3/) specifies torch 2.9.x. The lab installs inference dependencies explicitly, then uses --no-deps only for that wheel to avoid replacing PyTorch underneath torchvision. This is a tested local configuration outside the package's declared torch range. Use a dedicated environment. Colab GPU behaviour and independent review have yet to be verified.

CPU execution with cached archive and weights took 80 s including 53 s in the extraction loop. Zero-based date indices 3, 9, 15, 19, 21, 23, 30 and 36 span October 2018 to August 2019. Sixteen 32-pixel windows per patch keep the sequence length to 512 tokens. We average across dates, then weight each cell by parcel coverage. The spectral and encoder features use the same dates but have different spatial context.

Folds 1–3, 4 and 5 yield 1,430 training candidates, 792 validation fields and 717 test fields. Seeds 7, 21, 42, 77 and 123 give nested samples of 1, 5, 10, 25 and 50 per class. Fixed defaults for logistic regression with 500 maximum iterations, fitted scalers within each draw, three neighbours with cosine distance weighting. Validation macro F1 at seed 42 and ten per class was 0.785, 0.757 and 0.835 for spectral, neighbours and probe respectively. At 50 per class mean test accuracy was 0.921, 0.888 and 0.959. The chapter reports macro F1. Replaying from the saved cache reproduced the two score figures byte for byte. Independent draws share the same evaluation geography. AI assisted with preparation and testing.

## SAR evidence

Course issue [#15](https://github.com/satellite-image-deep-learning/course/issues/15) and the original Woodhouse video frame the lesson. The [SAR shortlist](sar.json) and [water segmentation shortlist](sar-water.json) record the techniques revision. Regenerate from the course root with

```sh
python tools/extract_resources.py ../techniques SAR 'sidgan|MERLIN|ESA-PhiLab/infrastructure' > sources/sar.json
python tools/extract_resources.py ../techniques Segmentation 'taylor-millin-reade/Flood-Mapping' > sources/sar-water.json
```

### Radar and labels

- [ESA’s SAR Basics tutorial](https://step.esa.int/docs/tutorials/S1TBX%20SAR%20Basics%20Tutorial.pdf#page=9) illustrates foreshortening, layover and shadow in figure 11. [Earth Engine's processing guide](https://developers.google.com/earth-engine/guides/sentinel1) describes orbit files, noise removal, calibration and geometric terrain correction. [Copernicus Global Flood Monitoring](https://global-flood.emergency.copernicus.eu/technical-information/glofas-gfm) lists advisory flags for wind, ice, snow and dry soil.
- [Bonafilia et al.](https://openaccess.thecvf.com/content_CVPRW_2020/html/w11/Bonafilia_Sen1Floods11_A_Georeferenced_Dataset_to_Train_and_Test_Deep_Learning_CVPRW_2020_paper.html) motivate water segmentation. The [v1.1 repository](https://github.com/cloudtostreet/Sen1Floods11) documents IW GRD, dB, VV/VH order, QC codes and public storage. [Event metadata](https://storage.googleapis.com/sen1floods11/v1.1/Sen1Floods11_Metadata.geojson) give 31 October 2018 for both Paraguay acquisitions and 15 February 2018 for Bolivia. Use the four actual split CSVs in v1.1/splits/flood_handlabeled for membership.
- The [image](https://storage.googleapis.com/sen1floods11/v1.1/catalog/sen1floods11_hand_labeled_source/collection.json) and [label](https://storage.googleapis.com/sen1floods11/v1.1/catalog/sen1floods11_hand_labeled_label/collection.json) collections say proprietary. Keep source imagery and reference masks outside the repository. The notebook fetches directly from the publisher. See [figure credits](../images/sar/ATTRIBUTION.md).
- [ETCI](https://github.com/sidgan/ETCI-2021-Competition-on-Flood-Detection) and [Flood-Mapping](https://github.com/taylor-millin-reade/Flood-Mapping) illustrate pseudo-labelling and fusion respectively. We did not run these external pipelines.

### Reproduction

The v1.1 hand-labelled split files enumerate 446 disjoint filenames across train, valid, test and bolivia. The 892 input and target TIFFs total 732,049,815 bytes. The extra S2Hand image Paraguay_149787 is for illustration only. The downloader checks the service MD5 on transfer. The bucket is versioned by folder and may change upstream. We verified matching CRS and pixel transforms within 0.00001 pixel, VV/VH descriptions, and membership in the three label codes. We exclude non-finite measurements in either channel everywhere.

The statistics sample starts at (0, 0) and takes every eighth row and column of valid training chips. Use per-channel percentiles 1 and 99, then standardise the clipped data. For thresholds we search the original dB scale in 0.5 dB steps on fixed validation centres, with equality classified as non-water. The neural decision rule is logit >= 0. Pooled test metrics include every valid pixel, without averaging per-chip scores. No acquisition-specific tuning.

Local CPU on Python 3.12, torch 2.16.0, TorchGeo 0.10.1, Lightning 2.6.6 and Rasterio 1.5.2. Cached notebook time 335.91 seconds. Seed 42, AdamW at 0.001, batch 16, six epochs on 128-pixel crops. Network fits took 69, 76 and 72 seconds in VV, VH and dual-channel order. Selected epochs 4, 2 and 4 with validation IoUs 0.558, 0.558 and 0.516. The 12-epoch GPU path uses 256-pixel crops and mixed precision. Colab timing and independent review remain open.

The notebook selects reference water fractions nearest 20% for comparison panels (Paraguay_1029191 and Bolivia_242570). The website shows predictions on the export chip instead. For sar-predictions.png, take the first Bolivia radar pair, apply the two raw thresholds and three saved checkpoints, mask only non-finite radar and plot the five binary maps. Predicted counts are 31,763, 32,017, 48,320, 40,735 and 56,785 over 101,623 valid radar pixels. The exported score GeoTIFF matched standalone dual-channel inference exactly, including CRS, transform and missing pixels. AI-assisted text, research, code and illustrations.

## Data fusion evidence

Course issue [#8](https://github.com/satellite-image-deep-learning/course/issues/8). Rebuild [the fusion shortlist](data-fusion.json) with `python tools/extract_resources.py ../techniques 'Data fusion' 'AMM-FuseNet|AnytimeFormer|CropTypeMapping' > sources/data-fusion.json`. The [SAR shortlist for flood segmentation](sar-water.json) points to [Flood-Mapping](https://github.com/taylor-millin-reade/Flood-Mapping), a dual-encoder example using another dataset. The external implementations are reading suggestions. The notebook uses its own controlled comparison.

### Inputs and provenance

- [Sen1Floods11 v1.1](https://github.com/cloudtostreet/Sen1Floods11) documents Sentinel-1 VV and VH in dB and Sentinel-2 Level-1C reflectance scaled by 10,000 with no QA band. See [SAR evidence](#sar-evidence) and [figure credits](../images/data-fusion/ATTRIBUTION.md) for access and rights. [Bonafilia et al.](https://openaccess.thecvf.com/content_CVPRW_2020/html/w11/Bonafilia_Sen1Floods11_A_Georeferenced_Dataset_to_Train_and_Test_Deep_Learning_CVPRW_2020_paper.html) describe the removal of majority-cloud chips, optical initial labels, manual corrections using VH and optical composites, and the Bolivia holdout.
- [Event dates](https://storage.googleapis.com/sen1floods11/v1.1/Sen1Floods11_Metadata.geojson) support the Paraguay and Sri Lanka examples. The matching calendar day in Paraguay alone cannot establish simultaneous acquisitions. We rely on official CSV membership, not event-level metadata counts.
- [Sentinel-2 catalogue](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S2_HARMONIZED) gives band meanings and native pixel sizes. B2, B3, B4, B8, B11 and B12 were selected by GeoTIFF description. [Xu (2006)](https://doi.org/10.1080/01431160600589179) motivates green and shortwave infrared contrast. Our baseline uses B3 and B11.
- All 446 IDs in the four published hand-labelled CSVs match optical chips. 1,338 distinct TIFF paths, 1,750,657,652 bytes. Align on event and chip ID, equal CRS, 512 × 512 shape and relative pixel transform within 0.00001 pixel of identity. This is a metadata check. It cannot detect an offset in the underlying imagery.
- Keep labels 0 or 1 where both radar values and all selected optical bands are valid and the green plus SWIR1 denominator is positive. Relative to the SAR lesson, this excludes 23,398 additional standard test pixels and 17,987 additional Bolivia pixels. Fully ignored chip counts are 1, 3, 2 and 0 for train, validation, test and Bolivia. The input mask comes from sensor validity. The hand label never masks the input.

### Reproduction

Every eighth row and column supplies a sample of valid training pixels. Clip to per-channel percentiles 1 and 99 and standardise with the clipped training mean and standard deviation. Calculate MNDWI before these transformations. Select the MNDWI threshold and U-Net checkpoints on pooled validation IoU over 256-pixel centre crops. MNDWI > 0.14 scored 0.738 on validation. All neural masks use a sigmoid threshold of 0.5. Report full-chip test metrics pooled over pixels, including dry chips. Compute event gain against the higher IoU of the S1 and S2 networks in each event. MNDWI is a separate baseline.

Optical data loss uses NumPy default_rng(42) with 90 draws from 0 to 3 in published test order. A chip loses a nested strip from its left, right, top or bottom respectively, growing in increments of 128 pixels. Set all six standardised optical channels to zero in this strip. The scoring mask, radar inputs and weights stay fixed. The lab reruns S2 and Early at each nonzero loss level and combines S2 with cached S1 scores. A single configuration of strips does not measure variability across mask shapes. No real cloud mask, retraining or modality dropout is involved.

The CPU run used Python 3.12, torch 2.16.0, TorchGeo 0.10.1, Lightning 2.6.6 and Rasterio 1.5.2. Notebook time was 682.73 s with cached inputs. Training used seed 42, AdamW at 0.001, batch 16, six epochs, 128-pixel crops and horizontal flips. The three fits took 101, 104 and 92 seconds. Best validation epochs were 5, 5 and 6 with pooled IoU 0.559, 0.734 and 0.771 for S1, S2 and Early. CUDA uses 12 epochs on 256-pixel crops with mixed precision. Colab GPU timing and independent verification remain pending.

The standard-test IoUs at full coverage were 0.791 for MNDWI, 0.5901 for S1, 0.7657 for S2, 0.7903 for Early and 0.7394 for Late. With the optical inputs entirely hidden the last four scored 0.5901, 0.0000, 0.0020 and 0.3687. We verified the masks are nested with exact areas on all 90 chips. The edge counts were 20 left, 23 right, 22 top and 25 bottom.

The lab displays the test and Bolivia chips closest to 20% reference water, Paraguay_1029191 and Bolivia_242570. To reproduce the website tabs, select test row 47 and apply the same masks with 0, 128, 256, 384 or 512 rows removed from the bottom. Plot the four neural decisions (0.5 inclusive), excluding missing sensor coverage. Calculate IoU against the valid hand-labelled subset. The exported example GeoTIFF has four score bands in S1, S2, Early, Late order. We checked its grid, common coverage and ensemble arithmetic. AI assisted with the code, writing, graphics and testing.

## Clouds evidence

[clouds.json](clouds.json) is the shortlist from the techniques section "Cloud detection & removal" with pattern `CloudSEN12|U-TILISE|UnCRtainTS|jnyborg/fcd`. Detection supplies a mask. The sequence models in the list attempt reconstruction and need different targets.

[cloudsen12.json](cloudsen12.json) is a separate byte-range index for the [TACO CC0 collection](https://huggingface.co/datasets/tacofoundation/cloudsen12/tree/f9490f7de11b4f387f72ef800e73ccbb754711de). See [Aybar et al. 2022](https://doi.org/10.1038/s41597-022-01878-2) for annotation and [2024](https://doi.org/10.1016/j.dib.2024.110852) for the extension. To recreate the sample at this revision:

1. Concatenate the five l1c shard indexes in part order. Keep label_type high and stac:raster_shape with side 512. The three official splits contain 8,490, 535 and 975 scenes in 1,698, 107 and 195 distinct regions. There are 2,000 regions in total.
2. Within each tortilla:data_split sort by tortilla:id, use pandas sample(frac=1, random_state=42), drop_duplicates("roi_id") keeping the first row, and take the first 256, 64 or 128 respectively. Match the test rows against the three extra shards by tortilla:id.
3. Read each nested record's TIFF offsets. Store [part, outer offset + first TIFF offset, total length of the adjacent pair, first TIFF length, SHA-256 of the pair]. For l1c use s2l1c and target, for extra use cloudmask_sen2cor and cloudmask_s2cloudless. The notebook pins this file by commit and checksum. It needs neither a TACO client nor the complete shards.
4. Check band descriptions, alignment and valid footprints. All 448 L1C scenes have three rows of zeros at the bottom and three columns at the right. All 33,162,368 test pixels inside the footprint have SCL codes 2–11. [SCL categories](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S2_SR_HARMONIZED), [cloud probability scaling](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S2_CLOUD_PROBABILITY) and [L1C bands](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S2_HARMONIZED) support the product interpretation.

Use [UNetMobV2_V2](https://huggingface.co/tacofoundation/CloudSEN12-models/tree/7eaa71a87756110f9ea220be93f1229a4a884830/UNetMobV2_V2) and the [reference inference code](https://github.com/IPL-UV/cloudsen12_models) for channel order and scaling. The model metadata has an inconsistent V1 name. The V2 path, strict state dictionary load and comparison to the archived cloudmask_unetmobv2_v2 support the choice. Full-tile CPU predictions agreed with the archive on 99.9876% or more of unpadded pixels on each of test indices 0, 1, 2, 3 and 101. This checks identity and preprocessing, not performance against human labels. Historical training overlap was not independently audited.

The illustrated scene is test index 101 (ROI_01174, 16 January 2019), chosen for the largest minimum class share across the four reference classes. It illustrates every label and is unrepresentative by design. The site figures come from the notebook. The diagram is a flat-ground calculation. AI assisted with writing, code, figures and testing.

The Apple M1 Pro CPU run took 311.35 s with cached data, including a 194 s fit. Python 3.12.11, torch 2.16.0, torchvision 0.29.2, Lightning 2.6.6, segmentation-models-pytorch 0.6.0, rasterio 1.5.2 and safetensors 0.8.0. Seed 42, AdamW at 0.001 with cosine decay, batch 16, random crops and horizontal flips. Eight CPU epochs at side 160. Best epoch 8, validation centre-crop mIoU 0.566. CUDA targets 15 epochs at side 256 with mixed precision. Timing on Colab and independent review are pending.

Pooled cloud F1 for SCL, s2cloudless at 50 inclusive, V2 and course U-Net was 0.742, 0.822, 0.923 and 0.838. Shadow F1 excluding s2cloudless was 0.303, 0.806 and 0.544. Full four-class mIoU for V2 and course was 0.737 and 0.566. Every NDVI denominator was positive. Cloud-only, cloud plus shadow and buffered V2 filtering retained 61.5%, 52.4% and 48.8% with 18.84%, 6.12% and 3.77% contamination. Score thresholds use a strict upper bound on one minus the clear probability, independently of the buffer.

A separate empty-cache run of the install, transfer and decode cells took 62 s after imports. We independently recomputed the example NDVI and the maximum-filter mask from the exported raster, checked its CRS and transform, and exercised the course checkpoint outside Lightning. The fresh Colab GPU check still needs an independent reviewer.

## Super-resolution evidence

[super-resolution.json](super-resolution.json) was extracted with the section "Super-resolution" and pattern `ESAOpenSR|SYNAPSE-SR`. The [benchmark paper](https://doi.org/10.1109/LGRS.2024.3401394) motivates consistency, synthesis and correctness. The [diffusion paper](https://doi.org/10.1109/JSTARS.2025.3542220) describes LDSR-S2. The current three-step sampler and back-projection follow the [implementation](https://github.com/ESAOpenSR/opensr-model), so this is a teaching comparison rather than a reproduction of the paper's results.

- [OpenSR-Test collection, version 100 NAIP](https://huggingface.co/datasets/isp-uv-es/opensr-test/tree/e4600b9c74a621adeec047e5f6cc7a2d70a58134/100/naip) provides the metadata, L2A band order, scaling and harmonised aerial references. The collection card lists MIT. The chapter includes the [upstream benchmark licence](https://github.com/ESAOpenSR/opensr-test/blob/main/LICENSE). Use the direct TIFFs and ignore unpaired sidecar files. All 62 metadata rows have unique regions and matching grids with 121 × 121 and 484 × 484 pixels. Acquisition dates differ on 17. The reference is harmonised to the source, so spectral agreement is not an independent test of physical reflectance. Neither model's training overlap was independently resolved.
- [LDSR-S2 checkpoint](https://huggingface.co/simon-donike/RS-SR-LTDF/tree/511900900f6b94e0315d47f21f2a9d988d9d238d) (MIT) uses the V1 weights, three DPM-Solver++ steps and back-projection with block averaging. [Lite loader](https://huggingface.co/tacofoundation/SEN2SR/blob/469e9b3a049f9320ba66b3a39b9655dbd31480b3/SEN2SRLite/NonReference_RGBN_x4/load.py) (CC0) supplies the CNN constructor and Fourier constraint. Load local verified weights, without executing remote Python. The lab records checkpoint and metadata SHA-256 digests.
- The CPU sample uses zero-based metadata indices 10, 36, 4, 0, 14, 28, 43, 54, chosen before scoring for visible tracks, agriculture and natural surfaces. ROI_13050 spans 24 and 25 September 2020. The worked example is paired on 1 May 2020. The extra detail tabs reproduce the notebook zoom (rows and columns 128:320 on the unpadded grid). Use the notebook RGB function and show the four-band mean absolute residual on a fixed 0–0.08 magma scale.
- Reflect three pixels before and four after each axis, remove the scaled padding, then score a further 16 pixels inside each edge. Use OpenSR-Test 1.3.3 with pixel L1 correctness, auto75 selection and percent classification. Disable additional histogram and position fitting to the target. The internal reference is bilinear interpolation of the cropped input. Our bilinear output is cropped after interpolation, which can differ at the boundary. Each model can select different pixels. The selected percentages and three class percentages are scene means. The five methods share the same 452 × 452 window for conventional scores.
- On an Apple M1 Pro CPU, Python 3.12.11, torch 2.16.0, opensr-model 1.2.3, sen2sr 0.8.5, diffusers 0.43.0, rasterio 1.5.2 and scikit-image 0.26.0, cached execution took 158.67 s. In nearest, bilinear, bicubic, Lite and LDSR-S2 order, MAE was 0.008101, 0.007694, 0.007402, 0.007143 and 0.007780. For the diffusion model, each scene starts at seed 42. Seeds 42–44 on ROI_02524 gave spread/error correlation 0.4004. CUDA uses seeds 42–46 on each of the first three scenes and scores all 62 scenes. The CPU run also checked Lite inference and OpenSR-Test on all 62 pairs separately. Full CUDA timing and independent Colab review remain pending.
- All 40 exported rows had unique scene and method keys. A separate NumPy check of the four-band GeoTIFF confirmed the 2.5 m grid, original bounds, 4 × 4 block averages and central MAE of 0.01088636 against the example reference. AI assisted with writing, implementation, plots and tests.

## Image preprocessing evidence

The [registration shortlist](image-preprocessing.json) points to an example of learning an unknown shift. The lab instead uses known window transforms to test grid alignment. It uses no third-party model weights or training code. [Rasterio’s reprojection example](https://rasterio.readthedocs.io/en/stable/topics/reproject.html) covers mapping between grids. Its [resampling guide](https://rasterio.readthedocs.io/en/stable/topics/resampling.html) explains how the sampling rule affects values. See [NumPy’s type guide](https://numpy.org/doc/stable/user/basics.types.html) for integer overflow.

[CloudSEN12+](https://doi.org/10.1016/j.dib.2024.110852) provides expert cloud and shadow labels. Use the same [TACO archive revision](https://huggingface.co/datasets/tacofoundation/cloudsen12/tree/f9490f7de11b4f387f72ef800e73ccbb754711de) and Level-1C units as the clouds chapter. Contains modified Copernicus Sentinel data (2019–2020). See [credits](../images/image-preprocessing/ATTRIBUTION.md).

1. From the Level-1C indexes described in [Clouds evidence](#clouds-evidence), take all five high-quality 512 × 512 records for each of ROI_00516 (train, Lane County) and ROI_06641 (test, Jackson County). These were selected as teaching examples. The held-out sequence includes one entirely cloudy and one entirely clear observation. No predictive performance is estimated.
2. Sort by region and acquisition date. For each inner index take the adjacent s2l1c and target TIFF byte ranges. The [notebook](../notebooks/image-preprocessing.ipynb) embeds the record IDs, part numbers, absolute offsets, lengths, cut points and SHA-256 checksums. Total download is 15,220,252 bytes. Remove three rows and columns of padding on the bottom and right. Use B04, B03, B02 and B08 in that order. Divide these archived digital numbers by 10,000 after casting to float32.
3. Fit per-band population statistics on 510,568 clear training observations. On the other region check a 12-column eastward offset between 200-pixel windows starting at columns 75 and 87 in the 20 September 2019 scene. The four-class mask differs on 9,998 of 37,600 common pixels by index and zero by coordinates. The 2,400 uncovered pixels are excluded. Repeating with 24 columns left 35,200 common pixels and 4,800 uncovered.
4. On the original grid, row and column 250 have three clear dates. Observed mean NDVI was 0.79547 and zero-filled mean 0.47728. The mean absolute difference across pixels was 0.26775. November alone gives zero valid counts and missing means. Tests also remove one NIR value and one complete acquisition. The nominal sequence has elapsed days 0, 60, 125, 335 and 355.

A local CPU run used Python 3.12.11, NumPy 2.5.5, Rasterio 1.5.2, Matplotlib 3.11.2, requests 2.34.2 and PyTorch 2.16.0. The full notebook took 14.8 seconds with dependencies installed and a fresh download, including 3.4 seconds after imports. AI assisted with the research, code, text and plots. Independent Colab review is pending.

## Prediction and post-processing evidence

On 23 December 2026 we opened the five files in the [map bundle](../images/prediction/prediction-map.zip) with the [RustGIS 0.12.0 CLI](https://github.com/opengeos/RustGIS/releases/tag/v0.12.0). Map export succeeded. The exported GeoJSON retained 29 features in EPSG:4326. The pixel centres in row 203, columns 126 and 129 (zero-based), both fell inside field 10 on either side of the join. Area was 4.6144 ha, mean score 0.6866 and edge false. This checks the files and geometry. The desktop screenshot and original click-through are from 0.9.0.

- The [techniques shortlist](prediction.json) led to the [SAHI paper](https://arxiv.org/abs/2202.06934). The [slicing configuration](https://github.com/obss/sahi/blob/d9b4148d843bd2dc12612bcab765163d357c1931/sahi/predict.py#L196-L199) and [box merge](https://github.com/obss/sahi/blob/d9b4148d843bd2dc12612bcab765163d357c1931/sahi/postprocess/utils.py#L408-L438) informed the example. We compare each remaining box with the highest-scoring anchor and merge the group once. We did not run the package, enlarge the crops, combine whole and sliced predictions or reproduce its benchmark.
- [UKFields weighting](https://github.com/Spiruel/UKFields/blob/73547f245314bdf26cd3768cc85a482d42db458e/code/utils.py#L199-L225) and [vectorisation](https://github.com/Spiruel/UKFields/blob/73547f245314bdf26cd3768cc85a482d42db458e/code/4_vectorise_preds.py#L7-L20) illustrate edge ramps and buffered tiles. Our symmetric ramp and separate radial Gaussian use the existing field U-Net. We did not run UKFields or copy its model or imagery.
- The [replay inputs](prediction/README.md) contain course predictions. To regenerate them, use the live switches with the previous CPU checkpoints. The default lab gets annotations from TorchGeo’s [VHR-10 source](https://huggingface.co/datasets/isaaccorley/vhr10/tree/7e7968ad265dadc4494e0ca4a079e0b63dc6f3f8) and three byte ranges from the [Luxembourg archive](https://data.source.coop/kerner-lab/fields-of-the-world-archive/luxembourg.zip). The offsets depend on the ZIP revision. Check the member names and SHA-256 digests before changing them. No aircraft photos or reference annotations are bundled. See [aircraft credits and split](#aircraft-detection-evidence) and [field credits and split](#field-instance-segmentation-evidence).
- [Rasterio features](https://rasterio.readthedocs.io/en/stable/topics/features.html) supports the polygon round trip. [RFC 7946](https://www.rfc-editor.org/rfc/rfc7946.html#section-4) specifies WGS 84. [RustGIS](https://rustgis.app/user-guide/data/) supplied the desktop workflow. We opened all five exported layers in RustGIS 0.9.0 on macOS and identified field 10 on both sides of the join. The [QGIS alternative](https://docs.qgis.org/latest/en/docs/user_manual/managing_data_source/opening_data.html) was not run.

On 2026-12-22 the default notebook took 29.2 s including kernel startup on an Apple M1 Pro CPU with up to four torch threads, installed packages and fresh downloads. Python 3.12.11, torch 2.16.0, torchvision 0.29.2, NumPy 2.5.5, matplotlib 3.11.2, Rasterio 1.5.2, SciPy 1.18.1, scikit-image 0.26.0, Shapely 2.2.0 and pyproj 3.8.0. Both optional live paths together took 48 s in the initial run with cached aircraft data, TorchGeo 0.10.1 and the checkpoints from the object detection and instance segmentation labs. Their results matched the replay to the displayed precision. The extended field evaluation and GeoPackage checks took 156 s including replay of detections with cached Luxembourg data, GeoPandas 1.2.1 and pyogrio 0.13.0. These times cover separate notebook runs.

- Aircraft checkpoint SHA-256 6de9051b334f3fd602879ccf39d0edf813653d005189a9d5ac117e1a093a7957. Same seed 42 image splits as the object detection lab. At score 0.70 and evaluation IoU 0.50, whole, tiled, global NMS and greedy IoS gave validation F1 0.940/0.871/0.933/0.944 and test F1 0.859/0.679/0.792/0.798. The test split contains 88 aircraft across 20 images.
- Field checkpoint SHA-256 e9c1f73ad1c7bf22db6689743dcba830ced98c6c649644c5e80157812f4a78e7. With 128-pixel windows and stride 64, the linear taper gave the smallest mean seam difference among the four overlap rules on 81 validation chips. At interior cutoff 0.35, pooled seam IoU across 84 test chips was 0.8087 whole, 0.8005 without overlap, 0.8103 crop, 0.8132 average, 0.8129 linear and 0.8133 radial. Moving the linear grid by half a stride gave 0.8125 on the same cross. The known parcel overlap between splits still applies.
- The map uses g0_00001_7, watershed markers at 0.65 and at least eight pixels per marker. There were 30 tile-local IDs and 29 scene-wide IDs, with 12 edge features. All 65,536 pixel IDs survived the GeoJSON round trip. The optional GeoPackage preserved the ID set and rounded areas in EPSG:32632. A synthetic 181 × 217 grid tested missing values and partial tiles.

AI assisted with the draft, code, diagrams and checks. Independent Colab review and GPU timing remain pending.

## Dataset creation evidence

- [Course issue 4](https://github.com/satellite-image-deep-learning/course/issues/4) asks about duplicate images, anomalies, suspect labels and leakage. The [techniques shortlist](dataset-creation.json) points to [sat-water](https://github.com/busayojee/sat-water) and [MECNet](https://github.com/zhilyzhang/MECNet) as water segmentation follow-ups. Neither provided this lab’s data, labels or benchmark results.
- The [rslearn NAIP and Sentinel-2 example](https://github.com/allenai/rslearn/blob/master/docs/examples/NaipSentinel2.md) informs date selection and window creation. Our [recipe](dataset-creation/acquire.py) creates separate 60 cm and 10 m grids with matching bounds. It uses the [NAIP](https://github.com/allenai/rslearn/blob/master/docs/data_sources/planetary_computer_Naip.md) and [Sentinel-2](https://github.com/allenai/rslearn/blob/master/docs/data_sources/planetary_computer_Sentinel2.md) Planetary Computer sources. It checks the returned item IDs before reading the windows. See [item IDs and bounds](dataset-creation/sources.json), [live environment](dataset-creation/requirements-live.txt) and [imagery credits](../images/dataset-creation/ATTRIBUTION.md). The compact teaching GeoTIFFs include band descriptions and source tags. Downloaded archives, model weights and execution outputs stay outside Git.
- [RustGIS 0.12.0 editing guide](https://github.com/opengeos/RustGIS/blob/v0.12.0/docs/user-guide/editing.md#annotating-an-image) documents the annotation and GeoJSON controls. The screenshot comes from the official macOS release. We opened the 1,000 × 1,000 NAIP raster, checked EPSG:32610, created a polygon layer with the class field, set water as the active class and drew six vertices. Desktop input became unavailable before completing the native export. The example GeoJSON was made separately by converting a visual trace of the projected image to longitude and latitude. This is a teaching label without independent review. The [annotation catalogue](https://github.com/satellite-image-deep-learning/annotation#geotiff-and-map-annotation) and [Labelme conversion demo](https://github.com/wkentaro/labelme-satellite-image-demo) distinguish native geospatial editing from conversion of pixel labels.
- [McFeeters (1996)](https://doi.org/10.1080/01431169608948714) supplies the green and near-infrared NDWI. The threshold, review area and 10 m uncertainty margin are illustrative. The photo date is 2024-06-14. The target date is 2024-06-12. An index disagreement on 2024-09-25 triggers review. It does not establish ground truth.
- [Roberts et al. (2017)](https://doi.org/10.1111/ecog.02881) informs the use of structured splits for different prediction tasks. The [catalogue script](dataset-creation/catalogue.py) queries Microsoft Planetary Computer for candidates in UTM zone 10N covering each 1.6 km square from 1 June to 10 July in 2022–24. Among items with scene cloud cover below 10%, choose the closest date to 12 June, then lower cloud cover and item ID. Only the Folsom illustration is labelled. No claim of per-chip cloud screening or model accuracy is made for the 18 catalogue items.

On 2026-12-22 the extended notebook ran in 13.4 s on an Apple M1 Pro CPU with both pinned downloads and dependencies already installed. Python 3.12.11, NumPy 2.5.5, Rasterio 1.5.2, Shapely 2.2.0, pyproj 3.8.0 and Matplotlib 3.11.2. Before adding the aircraft example, running with the optional live switch in a separate Python environment took 65.5 s with installed rslearn 0.1.20, planetary-computer 1.0.0, pystac-client 0.9.1 and torch 2.16.0. All three newly acquired arrays matched the supplied examples exactly, including grids. No personal access key was needed in these runs.

- The default rule gave 1,747 water pixels in the reviewed square versus 1,820 all-touched. One zero-valued near-infrared sample was masked by the raster metadata. After masking the boundary, missing values and unreviewed area, the counts were 1,052 land, 1,626 water and 922 ignore. Reopening the target preserved all 3,600 labels and their validity mask. NDWI at or below zero flagged 0 and 545 of the same 1,626 water pixels in June and September.
- The observations CSV SHA-256 is `6b48e57451cb5e6c8a1531860161a4b6c308fe3466ac0282966e9e798aec7688`. Each site-date gives four 96 × 96 pixel chip footprints at stride 64. Random assignment permutes the spatial roles with NumPy seed 42. Of 221,184 test pixel occurrences, 71,680 are covered by same-item training footprints. The spatial, temporal and combined versions shared no source items. The combined version kept 12/4/8 chips for train/validation/test, leaving 48 unused. The audit caught deliberately introduced duplicate records, impossible cloud cover, shared items and reversed dates.
- AI assisted with drafting, software, labelling, graphics and testing. The task does not require a GPU. Independent fresh Colab review is pending.

### Aircraft export check

- [RustGIS 0.12.0](https://github.com/opengeos/RustGIS/blob/v0.12.0/docs/user-guide/editing.md#rotated-boxes) documents the rotation handle, grid, class field and export. The desktop pane showed the Rotated Box option but desktop input was unavailable. We used the official `rustgis==0.12.0` Python package for all three annotations. Open each [NAIP chip](../images/dataset-creation/aircraft.zip), call `raster.imageGrid`, create an `annotationPolygons` layer with `layer.template`, then use `edit.addBox` with that frame, the measurements in the ZIP README and `attributes={"class": "aircraft"}`. Export with `Layer.to_geojson()`. RustGIS warned about missing higher-accuracy datum grids for NAD83. The Rasterio round trip recovered each centre and area to within 0.001 pixels and 0.001 square pixels respectively on this machine. Inspect overlays when changing GIS environments.
- [RF-DETR 1.13.2 dataset layout](https://github.com/roboflow/rf-detr/blob/1.13.2/docs/learn/train/dataset-formats.md) and [COCO reader](https://github.com/roboflow/rf-detr/blob/1.13.2/src/rfdetr/datasets/coco.py). On 2026-12-22 we unpacked the lab ZIP in a separate environment with `rfdetr[train]==1.13.2`. `CocoDetection` with category remapping and no transforms matched all three expected corner pairs. `build_roboflow_from_coco` loaded train, val and test at 384 × 384 with one label each (category 1 mapped to index 0). The Hayward box covered 4,806.6 square pixels versus 2,600 for the rotated rectangle. This checks the file format only. No weights or training were required.
- A second local run from a clean Python 3.12.11 environment with the notebook runner, Matplotlib, NumPy and Pillow 13.0.0 already present took 49.5 s including installation of the GIS dependencies and requests 2.34.2. The exported PNGs matched the original RGB bands exactly. For each chip the converter rejected an empty collection, an incorrect class, a label from another airport and a box shifted across the image edge.

## Reading order and navigation checks

On 2026-12-22 we reran all cells of the three notebooks with updated titles or cross-references at [0829523](https://github.com/satellite-image-deep-learning/course/commit/082952346c1d50403969a6fc8d1045697ed84946). The executable code and splits were unchanged. The labs ran concurrently on an Apple M1 Pro CPU in a fresh Python 3.12.11 environment with PyTorch 2.16.0, torchvision 0.29.2, TorchGeo 0.10.1, Lightning 2.6.6, segmentation-models-pytorch 0.6.0 and Rasterio 1.5.2. Timings include kernel startup and reflect shared CPU use. The two training labs reused cached inputs and encoder weights.

| Lab | Elapsed | Result |
|---|---:|---|
| [Building segmentation](#building-segmentation) | 13 min 20 s | The split digest matched. Epoch 18 gave 47.24% building IoU on 160 test chips. |
| [SAR](#sar-evidence) | 8 min 34 s | VH U-Net water IoU was 0.596 on the standard test and 0.698 on the held-out Bolivia event. |
| [Prediction](#prediction-and-post-processing-evidence) | 1 min 15 s | Default replay gave 79 matches for 88 test aircraft with whole images. The field map preserved all 65,536 pixel IDs after export and rasterisation. |

Codex assisted with editing and validation. Independent Colab review remains pending.

## Image registration evidence

- [OpenSR-Test](https://huggingface.co/datasets/isp-uv-es/opensr-test/tree/e4600b9c74a621adeec047e5f6cc7a2d70a58134/100/naip) provides the Sentinel-2 L2A and harmonised NAIP pair. The [benchmark paper](https://doi.org/10.1109/LGRS.2024.3401394) describes the reference data. We checked the bounds, CRS and pixel spacing for ROI_02524. As in the super-resolution lab we use B04, B03, B02 and the first three reference bands. The lab measures recovery of an added translation only.
- [SpaceNet 9](https://github.com/SpaceNetChallenge/SpaceNet9) documents the training triples, CSV coordinate order and challenge protocol. See [Hänsch et al.](https://doi.org/10.1109/JSTARS.2026.3666103) and [figure credits](../images/image-registration/ATTRIBUTION.md). The specific public training ZIP includes the non-commercial terms in LICENSE and open_data_protocol.pdf. The notebook downloads it from the original host. The simplified forward point error on a downsampled crop is separate from the official dense displacement challenge score.
- [QGIS Georeferencer](https://docs.qgis.org/latest/en/docs/user_manual/managing_data_source/georeferencer.html) describes choosing points from the canvas and setting the transformation. The optional walkthrough follows the documentation. [OpenCV phase correlation](https://docs.opencv.org/4.x/d7/df3/group__imgproc__motion.html), [geometric transformations](https://docs.opencv.org/4.x/da/d54/group__imgproc__transform.html) and [robust affine estimation](https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html) support the classical experiments. The [ESA SAR tutorial](https://step.esa.int/docs/tutorials/S1TBX%20SAR%20Basics%20Tutorial.pdf) illustrates radar distortions.
- The [techniques shortlist](image-registration.json) led to [LoFTR](https://arxiv.org/abs/2104.00680) and [Siamese ShiftNet](https://github.com/simon-donike/Siamese_ShiftNet). The latter is a historical example of direct shift prediction, marked deprecated upstream. We use [Kornia's LoFTR](https://kornia.readthedocs.io/en/latest/models/loftr.html) outdoor checkpoint and load the state dictionary with weights-only mode. No retraining or replication of the original benchmarks.
- [XoFTR](https://arxiv.org/abs/2404.09692) was developed for visible–thermal matching. We use the authors' [Apache 2.0 implementation](https://github.com/OnderT/XoFTR/tree/e0fbea431b30be9742effbf5577c90aa8eb938f9), inference configuration and [640 safetensors conversion](https://huggingface.co/image-matching-models/xoftr/tree/267abda155893e5949b24f027da3f50d71bd8036). The notebook checks downloaded data and weights by SHA-256 and the 13 source files by a combined digest. Both model state dictionaries loaded with all keys matching. [Corley et al.](https://arxiv.org/abs/2604.10217) and [rsim](https://github.com/isaaccorley/rsim) motivate testing a pretrained matcher on SAR. The input scale, region, fit and point selection here differ from their evaluation.

### Reference run

On 2026-12-23 the seven experiments took 124.6 seconds on an Apple M1 Pro CPU, including the install cell and fresh downloads. Python 3.12.11, PyTorch 2.16.0, torchvision 0.29.2, matplotlib 3.11.2, NumPy 2.5.5, ipykernel and nbconvert were already installed. The run used four PyTorch threads, two OpenCV threads, opencv-python-headless 5.1.0.95, rasterio 1.5.2, kornia 0.9.2, safetensors 0.8.0, einops 0.8.2 and yacs 0.1.8. After adding the three-metre count, a cached execution took 24.5 seconds and reproduced the earlier metrics. Independent Colab review and CUDA timings are pending. Codex assisted with the notebook, prose, visual picks, plotting and checks.

**RGB**. Enlarge the 121 × 121 view to 484 × 484, trim a two-pixel border on each view, then shift the moving image by (+24, −16) on the 2.5 m grid. Use the six approximate visual correspondences in section 1 for the manual fit. The 64 synthetic checkpoints are the Cartesian product of 60 through 410 at intervals of 50, displaced in the moving image. Mean errors in pixels were 28.84 uncorrected, 0.54 manual, 0.17 phase, 0.08 SIFT and 0.25 LoFTR. Moving the first destination click 60 pixels east increased the manual error to 19.81. SIFT retained 357/364 matches and LoFTR retained 2,403/2,861 at a three-pixel RANSAC threshold.

**SAR**. We explored three candidate windows of the same training scene and inspected aggregate residuals before choosing a window with recognisable roads, distributed labels and usable learned matches. These checks were excluded from fitting, but were visible during example development. This is an illustration of within-scene error, not a blind test. Read optical window (column 6144, row 512, width 3072, height 1280) in 02_optical_train_01.tif. Use factor-four aggregation and place the smoothed radar on that grid using metadata. Of 151 rows, 45 pairs are inside both views. Fit on zero-based data rows 7, 36, 35, 49, 48, 46, 87, 92 and 85. Score all methods on the remaining 36. Working spacing is 1.220703125 m in EPSG:32637. Both exported rasters reopened at 768 × 320 with identical transforms, bounds and CRS.

Mean errors in metres were 19.02 grid only, 7.28 manual, 13.76 mutual information and 7.04 XoFTR. SIFT retained 3/5 candidates and failed the six-inlier rule. Mutual information selected (+9, +11) on a common interior. XoFTR retained 60/420 matches. Respectively 0, 4, 3 and 5 of the 36 checks met a three-metre tolerance for the four scored methods. At row 47 the error fell from 26.65 working pixels to 13.64 with mutual information and 8.13 with XoFTR. Different hardware or dependencies can change the match sets.

Run [the figure script](image-registration/diagrams.py) with `%run -i path/to/diagrams.py` after executing the notebook to regenerate the chapter illustrations under `registration-figures/`. It uses the notebook arrays and expects the XoFTR fit to pass the inlier rule. The printed scores and plots describe this CPU run.

## Data augmentation evidence

The [augmentation lab](../notebooks/augmentation.ipynb) compares five policies using the optical component of the [data fusion experiment](#data-fusion-evidence). The trained models and their outputs are course experiments. No upstream accuracy serves as a baseline.

### Source checks

- [Cloud to Street](https://github.com/cloudtostreet/Sen1Floods11) documents the units, naming and v1.1 data. [Bonafilia et al.](https://openaccess.thecvf.com/content_CVPRW_2020/papers/w11/Bonafilia_Sen1Floods11_A_Georeferenced_Dataset_to_Train_and_Test_Deep_Learning_CVPRW_2020_paper.pdf) describe the optical and radar labelling aids, exclusion of predominantly cloudy scenes and Bolivia evaluation. The hand-labelled splits alone supply our samples. See the proprietary collection entries in the [credits](../images/augmentation/ATTRIBUTION.md).
- [Sentinel-2 catalogue](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S2_HARMONIZED) supplies the band meanings and sampling distances. Read B2, B3, B4, B8, B11 and B12 by the GeoTIFF descriptions in that order. Divide by 10,000. Band dropout sets standardised values to zero. The gain interval, square gap, blur and noise are teaching choices with no measured sensor calibration.
- [TorchGeo transforms](https://docs.torchgeo.org/en/stable/tutorials/transforms.html) and [Kornia](https://kornia.readthedocs.io/en/latest/augmentation.container.html) show how to pass multiple targets through one set of transforms. The lab uses TorchGeo to build the U-Net, Kornia for the blur illustration and explicit PyTorch operations for the training transforms. [MixChannel](https://doi.org/10.3390/rs13112181) uses another observation of the same location to replace individual bands. [Ayala et al.](https://isprs-archives.copernicus.org/articles/XLIII-B3-2022/25/2022/) study repeat observations for building and road mapping. Neither is one of our five training policies.
- Rebuild [augmentation.json](augmentation.json) with `python tools/extract_resources.py ../techniques 'Change detection' 'IAug_CDNet' > sources/augmentation.json`. [IAug_CDNet](https://github.com/justchenhao/IAug_CDNet) illustrates insertion of instances in change detection. Its generator, synthetic examples and downstream detection training were not independently reproduced. No code or weights from it are included.

### Reproduction

Read the official flood_train_data, flood_valid_data, flood_test_data and flood_bolivia_data CSVs in order. SHA-256 of the 892 relative TIFF paths in that order (optical then label per row, LF separators, no terminal LF) is `4a75167e52530bf2a3a6de72fea0d96797e4d6bd6686f699c89225c695963892`. The 446 pairs total 1,021,161,717 bytes. Reused the fusion cache and separately checked first-time downloads for all four CSVs and the first optical and label pair in each split against cached bytes.

Check matching IDs, CRS, dimensions and affine grids to 0.00001 pixel. Ignore −1 labels and masked or non-finite optical coverage. There is no radar or water-index validity requirement here, so the scored pixels differ slightly from the fusion chapter. Counts before cropping were 57,216,857 valid pixels in 252 training chips, 20,284,633 in 89 validation chips, 20,443,939 in 90 standard test chips and 2,849,799 in 15 Bolivia chips. Omit one fully ignored training chip. Sample every eighth row and column with a valid label in training only. Clip to each band’s 1st and 99th percentiles, then standardise with its clipped mean and standard deviation.

Local Apple M1 Pro CPU with four PyTorch threads, Python 3.12.11, torch 2.16.0, torchvision 0.29.2, TorchGeo 0.10.1, Lightning 2.6.6, Rasterio 1.5.2, Kornia 0.9.2, NumPy 2.5.5, pandas 3.1.2 and Matplotlib 3.11.2. The full run used a fresh environment with data and ImageNet weights cached. Training draws one 128 × 128 crop per chip per epoch on CPU, six epochs, batch size 16, AdamW at 0.001. CUDA uses ten epochs, 192 × 192 crops and mixed precision. Reseed model initialisation, loader shuffle and the NumPy augmentation generator at 42 for each policy. A single worker samples all settings, including unused ones. Select checkpoints at a probability cut-off of 0.5 on validation centres of 256 × 256. Evaluate full chips, pool counts before calculating ratios and retain the same scoring pixels when hiding B8.

Five fits took 419 seconds together in the local run. A second reduced run to check the 192-pixel path overlapped part of the final fit. Individual timings are approximate.

| Run | Best epoch | Validation IoU | Fit seconds |
|---|---:|---:|---:|
| A | 6 | 0.773 | 84 |
| B | 6 | 0.769 | 77 |
| C | 6 | 0.714 | 76 |
| D | 6 | 0.637 | 74 |
| E | 5 | 0.743 | 106 |

Pooled CPU scores at the selected checkpoints follow. The last condition uses standard test chips with B8 replaced by its training mean everywhere.

| Run | Condition | Water IoU | Precision | Recall |
|---|---|---:|---:|---:|
| A | Standard | 0.7965 | 0.8949 | 0.8786 |
| A | Bolivia | 0.7485 | 0.9429 | 0.7841 |
| A | No NIR | 0.3985 | 0.9286 | 0.4111 |
| B | Standard | 0.7710 | 0.9337 | 0.8156 |
| B | Bolivia | 0.1054 | 0.9591 | 0.1059 |
| B | No NIR | 0.2801 | 0.9635 | 0.2831 |
| C | Standard | 0.7511 | 0.8016 | 0.9226 |
| C | Bolivia | 0.6740 | 0.6960 | 0.9553 |
| C | No NIR | 0.4146 | 0.9680 | 0.4204 |
| D | Standard | 0.7171 | 0.7580 | 0.9302 |
| D | Bolivia | 0.6359 | 0.6571 | 0.9518 |
| D | No NIR | 0.4145 | 0.9093 | 0.4324 |
| E | Standard | 0.7820 | 0.8525 | 0.9043 |
| E | Bolivia | 0.7403 | 0.7951 | 0.9148 |
| E | No NIR | 0.4866 | 0.9571 | 0.4974 |

The four-view comparison uses B at the same checkpoint, selected by recipe before the test. Warm up once on four chips, measure inference only in batches of four and undo each quarter turn before averaging probabilities. One view took 31.54 seconds with IoU 0.7710, precision 0.9337 and recall 0.8156. Four views took 99.68 seconds with IoU 0.7723, precision 0.9346 and recall 0.8164. These are single timings on one CPU. The run took 799 seconds from the end of imports through the final prediction plots with cached inputs. The five fits account for about seven minutes. No measured GPU time or independent Colab verification yet.

After seeing the pooled results we inspected the Bolivia chip with the largest reference water area (Bolivia_129334) and the two extremes of E minus C chip IoU without B8, restricted to chips with at least 1,000 labelled water pixels (Sri-Lanka_534068 and Spain_7558720). These selections illustrate errors and were not used to tune the models. Figures were regenerated with a common square-root display stretch. The spectrum plot uses all sampled training chips because the example river alone contained no bright land meeting the filter.

The full comparison ran in a fresh local Jupyter kernel. A separate reduced end-to-end CPU run used 192-pixel crops, 17 training chips and a single epoch to check the larger tensor path. Synthetic tests checked matched crops across all five policies, common rotations for images and labels, shared versus independent gains, mean fill, excluded labels in the loss and counts, and reversing rotations on rectangular probability maps. Treat the results as one paired seed on a short schedule. Use several seeds and additional held-out events before choosing a policy for another survey.

## Active learning evidence

[Chapter](../active-learning.qmd) · [Notebook](../notebooks/active-learning.ipynb) · [Field review ZIP and credits](../images/active-learning/ATTRIBUTION.md)

### Sources and scope

- The [PASTIS-R paper](https://arxiv.org/abs/2112.07558), [benchmark](https://github.com/VSainteuf/pastis-benchmark) and [TorchGeo subset](https://huggingface.co/datasets/torchgeo/PASTIS-R-100/tree/acd0180e834e40934b79c0121f606d4f8ca3299d) document the imagery, parcel rasters and folds. The [foundation model evidence](#foundation-model-evidence) describes the eight dates, reference-based six-crop eligibility filter, missing-band substitutions, normalisation and pooling used here. Only the selected labels are available to the classifier. The candidate pool itself assumes known eligible instances.
- [Ai2’s report](https://allenai.org/papers/olmoearth-v1-2) and [inference example](https://github.com/allenai/olmoearth_pretrain/blob/340df0abfc67a911fdc7894c6789797866a955bc/docs/Inference-Quickstart.md) support the frozen representation. Load [OlmoEarth v1.2 Tiny](https://huggingface.co/allenai/OlmoEarth-v1_2-Tiny/tree/12a9fdbfeff905d7e147e7497f9f7a95c518eefc) at revision `12a9fdbfeff905d7e147e7497f9f7a95c518eefc`. Include the Ai2 licence and require its Section 2 restrictions downstream. No source archive, model weights or encoder cache are committed.
- [Sener and Savarese](https://arxiv.org/abs/1708.00489) motivate covering feature space. The course uses greedy farthest-first sampling in cosine distance. The 50-field shortlist and the four-way comparison are local choices.
- Recreate [active-learning.json](active-learning.json) with `python tools/extract_resources.py ../techniques 'Active learning' 'DIAL|AL4EO|whales' > sources/active-learning.json`. [DIAL](https://github.com/alteia-ai/DIAL) connects label acquisition with segmentation, [whales](https://github.com/microsoft/whales) illustrates rare object detection and [AL4EO](https://github.com/Romain3Ch216/AL4EO) connects acquisition with GIS. We did not reproduce their prepared training stages, survey labels or split settings. No upstream scores are used.

### Protocol and local results

The SHA-256 of the ordered 2,939 × 3 matrix of patch ID, instance ID and fold (C order, little-endian signed 64-bit integers) was `88bc4cbe910c664e9c2663fdf8a0cf135c081519a46e103286040e578dcc57af`. The initial pilot used the saved foundation lab features with training folds 1–3 and validation fold 4. The standalone lab recomputed the features and reproduced those validation means. Fold 5 had already been used in the foundation models chapter. This acquisition comparison reserved it for evaluation at 90 labels.

Use NumPy default_rng with seeds 0 through 9. For each seed all four methods draw the same 30 initial indices from 1,430 eligible training fields without replacement. Repeat six batches of ten. StandardScaler and LogisticRegression with max_iter 500 fit only the purchased rows at every budget. The chooser uses uniform random sampling, highest predictive entropy in nats, greedy diversity across the pool or that same greedy rule among the 50 highest-entropy candidates. Update distances after each pick in a batch without using the batch labels. The 1,430-square similarity matrix uses only training embeddings. Seed 9 had no winter barley initially.

Each cell below is mean six-class macro F1 across ten starts. Report the population standard deviation on the test set. The repeated starts use the same 792 validation and 717 test fields. They describe variability in selection on one split.

| Acquisition | Validation 30 | 40 | 50 | 60 | 70 | 80 | 90 | Test 90 | Test SD | Test wins vs random |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Random | 0.693 | 0.707 | 0.717 | 0.737 | 0.756 | 0.775 | 0.793 | 0.789 | 0.065 | — |
| Entropy | 0.693 | 0.768 | 0.784 | 0.812 | 0.821 | 0.837 | 0.846 | 0.854 | 0.024 | 9 |
| Diversity | 0.693 | 0.696 | 0.704 | 0.711 | 0.720 | 0.727 | 0.767 | 0.764 | 0.066 | 3 |
| Hybrid | 0.693 | 0.746 | 0.780 | 0.812 | 0.831 | 0.828 | 0.844 | 0.873 | 0.027 | 9 |

A local Apple M1 Pro CPU run used Python 3.12.11, torch 2.16.0, torchvision 0.29.2, TorchGeo 0.10.1, olmoearth-pretrain 0.1.3 in inference mode, scikit-learn 1.10.0, NumPy 2.5.5, pandas 3.1.2, Matplotlib 3.11.2, Rasterio 1.5.2, pyproj 3.8.0 and Shapely 2.2.0. All cells executed in a new kernel in 64.8 seconds from first to last cell with dependencies installed and the archive and weights cached. The 53.1 seconds after imports included 46.0 seconds extracting features and 1.97 seconds running the selection and validation loop. The CSVs contain all paired scores. Fresh Colab GPU timing and independent verification are pending.

### Review pack checks

See the RustGIS 0.12.0 [data](https://github.com/opengeos/RustGIS/blob/v0.12.0/docs/user-guide/data.md), [editing](https://github.com/opengeos/RustGIS/blob/v0.12.0/docs/user-guide/editing.md) and [CLI](https://github.com/opengeos/RustGIS/blob/v0.12.0/docs/cli.md) guides. Tile 30UXV has footprints in EPSG:2154. Their UTM 30N extents are 1,280 m squares. Use the recovered origin and 10 m spacing, then convert polygons to WGS84 longitude and latitude. Every exported mask matched the instance raster after a read-back and rasterisation check.

The example ZIP uses the first ten entropy requests of seed 0 across eight patches. It contains no crop labels or model scores. The official RustGIS 0.12.0 macOS ARM CLI loaded both patch 10007 RGB rasters and the ten polygons together, rendered the aligned map and exported all ten features after two simulated attribute edits. The optional import accepted one trial label, skipped an unsure response and eight pending rows, and refitted on 31 rows. Reordering preserved the mapping. Unknown IDs, duplicates, missing features and a misspelling were rejected. These trial edits are excluded from scores and the distributed pack. AI assisted with research, prose, code, plots and tests.

## Vision-language models evidence

[Chapter](../vision-language-models.qmd) · [Notebook](../notebooks/vision-language-models.ipynb) · [Image credits](../images/vision-language-models/ATTRIBUTION.md)

### Sources and scope

- [EuroSAT RGB](https://zenodo.org/records/7711810) and the [authors’ repository](https://github.com/phelber/EuroSAT) document the Sentinel-2 imagery and ten classes. The 94.7 MB archive has the same SHA-256 as the first classification lab. The [MIT licence](../images/classification/EuroSAT-LICENSE.txt) accompanies the figures.
- The [CLIP paper](https://proceedings.mlr.press/v139/radford21a.html) describes contrastive training and zero-shot transfer. The [OpenCLIP conversion of OpenAI ViT-B/32](https://huggingface.co/timm/vit_base_patch32_clip_224.openai/tree/a6f597a30f7b82c51704746581f9a4e41421e878) supplies the 605 MB safetensors file and specifies QuickGELU.
- The [RemoteCLIP paper](https://doi.org/10.1109/TGRS.2024.3390838) explains caption construction and the gap between overhead pretraining imagery and small EuroSAT tiles. The [authors’ example](https://github.com/ChenDelong1999/RemoteCLIP/blob/a6a4787507e441f444c20404c90dd18520a8960d/README.md#load-remoteclip) uses the standard OpenCLIP ViT-B-32 configuration. The notebook verifies the [605 MB checkpoint](https://huggingface.co/chendelong/RemoteCLIP/tree/bf1d8a3ccf2ddbf7c875705e46373bfe542bce38) and the CLIP file against their published SHA-256 values. Both transforms use bicubic resizing, a 224-pixel crop and CLIP RGB normalisation. Keep these configurations with the weights. The comparison includes the activation difference. It cannot isolate the effect of pretraining data alone.
- The [techniques shortlist](vision-language-models.json) points to RemoteCLIP and IBM’s [multispectral extension](https://github.com/IBM/MS-CLIP). The green assessment concerns [retrieval on paired captions](https://github.com/ChenDelong1999/RemoteCLIP/blob/a6a4787507e441f444c20404c90dd18520a8960d/retrieval.py). We use a separate EuroSAT class-relevance experiment. The multispectral checkpoint and its evaluation prompts remain unverified here. The RemoteCLIP code repository has an Apache 2.0 licence. The checkpoint page has no separate model card. Check weight and data permissions before redistributing models.

### Gallery and evaluation

Sort the JPEG paths and class names. Use one NumPy default generator seeded with 42 to shuffle each class in turn and take the first 100 per class. This is the first classification notebook’s training subset. Shuffle the combined paths once more using the same generator. The SHA-256 of the UTF-8 paths joined with LF and no final newline is `5e11ea956393eaac84eb893a2e71392d9327237e6d78ef52b688eba93d5a3ae8`.

The two frozen encoders rank the same gallery for 30 prompts each. There is no task-specific fitting, geographic test split or guarantee the imagery was absent during pretraining. Each query has 100 class matches. Sort unrounded cosines in descending order with stable ties. P@10 counts class matches among the first ten divided by ten. AP averages precision at all 100 matching ranks. Average both measures equally over the ten prompts of each type. A random ranking has expected P@10 of 0.10. This simple label rule cannot measure all details in a phrase.

### Local CPU run

Python 3.12.11 on Apple M1 Pro with four PyTorch threads, torch 2.16.0, torchvision 0.29.2, open_clip_torch 3.2.0, NumPy 2.5.5, Pillow 13.0.0 and Matplotlib 3.11.2. A separate fresh Python environment with Jupyter, NumPy, Matplotlib, PyTorch and torchvision already installed took 169 seconds to run the notebook including the install cell and all three downloads. The cold and cached runs produced identical ranked lists, metrics and plots. Running all cells with packages and downloads cached took 39 seconds. Model loading and image indexing took 9.6 s for CLIP and 9.5 s for RemoteCLIP. One subsequent query took 0.025 s excluding the figure and export. Small changes in floating-point scores could reorder close results.

| Model | Name P@10 / mean AP | Satellite P@10 / mean AP | Description P@10 / mean AP |
|---|---|---|---|
| CLIP | 0.60 / 0.399 | 0.57 / 0.330 | 0.54 / 0.399 |
| RemoteCLIP | 0.52 / 0.346 | 0.46 / 0.324 | 0.44 / 0.337 |

The lab saves ordered paths with each image index, `metrics.csv` for the 60 searches, `top10.csv` for their 600 ranked results and `shortlist.csv` for the last custom query. All stay local. Independent Colab verification and GPU timing are pending. Please run the linked notebook in a fresh Colab runtime and record hardware, elapsed time, gallery digest and scores. AI assisted with research, editing, implementation and checks.

## Cloud removal evidence

[Chapter](../cloud-removal.qmd) · [Notebook](../notebooks/cloud-removal.ipynb) · [Figure credits](../images/cloud-removal/ATTRIBUTION.md)

### Sources and scope

- The [EarthNet2021 paper](https://arxiv.org/abs/2104.10066) describes the forecasting challenge. We join the ten context dates with the twenty target dates for retrospective reconstruction. The [official archive](https://huggingface.co/datasets/earthnet2021/earthnet2021/tree/6e568fe04e826fd42e2c8ef29e3501723b7d1ef5/ood) provides the imagery and quality masks. [CC BY-NC-SA 4.0](../images/cloud-removal/EarthNet2021-LICENSE.txt) applies to the data and adapted figures.
- The [U-TILISE paper](https://arxiv.org/abs/2305.13277) describes the architecture, Sentinel-2 processing, test split and simulated gaps. Follow the authors’ [data loader](https://github.com/prs-eth/U-TILISE/blob/1ea50fe1e4f1840a14b3f23062334077fc5f943b/lib/datasets/EarthNet2021Dataset.py) for the first date at start plus four days, five-day spacing, B02/B03/B04/B08 order and clipping reflectance to [0, 1]. The [positional encoding helper](https://github.com/prs-eth/U-TILISE/blob/1ea50fe1e4f1840a14b3f23062334077fc5f943b/lib/datasets/dataset_tools.py) counts days since 1 January from zero. The [demo configuration](https://github.com/prs-eth/U-TILISE/blob/1ea50fe1e4f1840a14b3f23062334077fc5f943b/configs/demo.yaml) specifies the model, one-valued gaps and day-of-year encoding. The lab uses the original MIT-licensed inference modules, keeps their licence locally and obtains the [authors’ EarthNet2021 checkpoint](https://share.phys.ethz.ch/~pf/stuckercdata/u-tilise/checkpoints/) directly. We found no separate weight licence in the download directory. Check with the authors before redistributing weights.
- The [techniques shortlist](cloud-removal.json) points to the authors’ full IID benchmark. This teaching subset uses the **OOD** split and its own rules for target dates, masks and metrics. The [UnCRtainTS paper](https://arxiv.org/abs/2304.05464) motivates checking uncertainty. The [SEN12MS-CR-TS implementation](https://github.com/PatrickTUM/SEN12MS-CR-TS) provides paired radar and optical time series. Neither alternative was executed here.

### Reproduction

The notebook checks SHA-256 before reading the files or importing code. The three downloads total 112,012,939 bytes.

| File | SHA-256 |
|---|---|
| EarthNet2021 `ood_028.tar.gz` | `9d651094b33bb6b908e7fa33388be6fe64bc7d43a2446e2a8fffbc590469496c` |
| U-TILISE ZIP at `1ea50fe1e4f1840a14b3f23062334077fc5f943b` | `d85a23b9bb81b48b43958b97e5af7511d49596b50b59073802d695a2c5c64c3a` |
| `utilise_earthnet2021.pth` | `e01ab1908d8fa868acc655c07ec3b1a7516057311c62be500b7ea2f00c7e54b1` |

Use all 14 time series in this archive, sorted by ID. All are on 33VXK. No local fitting or validation split. The checkpoint uses the authors’ training split. Select the first minimum invalid fraction at indices 8 through 21. Exclude dates with at least 80% invalid pixels from the four preceding and four following candidates. Transfer the mask closest to 35% invalid from the next series cyclically. The wider test drops context dates within 15 days inclusive. One window already lacks those dates. For the real example choose the date closest to 35% invalid among indices 8 through 21 of cube 9, without adding a mask.

Use the original mask and reject non-finite bands before computing any baseline. Score only newly hidden pixels with clear observations on both sides in both tests. SHA-256 of the stacked 14 × 128 × 128 Boolean scoring masks in C order is `a9dd293169ec21bd8fda88d8e7f42de6791aa661d1fcb033a97603c03d304544`. NDVI additionally requires positive red plus near infrared for the measurement and all eight predictions. Pool absolute errors by pixel, weighting the four reflectance bands equally. These are correlated samples from one tile. They do not establish generalisation across regions.

### Observed CPU run

A fresh Python 3.12.11 environment on Apple M1 Pro with PyTorch 2.16.0, NumPy 2.5.5 and Matplotlib 3.11.2 installed took 82 seconds for all cells, including the data, code and weight downloads. The 28 masked inferences and baseline comparisons took 14.2 seconds. Four CPU threads. The cached run produced the same per-cube scores. No independent Colab verification or GPU timing yet. Please run the notebook in a fresh Colab runtime and report the hardware, elapsed time, counts and errors.

| Method | Four-band MAE, original / wider | NDVI MAE, original / wider |
|---|---|---|
| Previous | 0.01080 / 0.01599 | 0.06617 / 0.09835 |
| Nearest | 0.00935 / 0.01575 | 0.05144 / 0.09836 |
| Linear | 0.00745 / 0.01096 | 0.04486 / 0.07558 |
| U-TILISE | 0.00451 / 0.00683 | 0.04261 / 0.06382 |

Of 80,812 newly hidden pixels, 68,967 qualified for band scores and 68,950 for NDVI. The median bracketing span changed from 15 to 55 days. The real example retained 8,994 measurements, filled 6,867 gaps and left 523 missing. There is no ground reference for these real gaps. The reconstruction NPZ has source ID and pixel coordinates only. Keep it and the 112-row CSV in `removal-results/` locally. AI assisted with source review, implementation, plots, tests and writing.

## Uncertainty and calibration evidence

- The [EuroSAT authors](https://github.com/phelber/EuroSAT), [paper](https://doi.org/10.1109/JSTARS.2019.2918242) and [Zenodo release](https://zenodo.org/records/7711810) identify Sentinel-2, the ten classes, 27,000 labelled images and RGB JPEG encoding. The [MIT notice](../images/classification/EuroSAT-LICENSE.txt) matches the authors’ licence. Contains modified Copernicus Sentinel data. The two image panels use the original JPEGs and a resampled view. The two plots use course predictions.
- [Guo et al.](https://proceedings.mlr.press/v70/guo17a.html) support temperature scaling and the binned calibration comparison. The [reference implementation](https://github.com/gpleiss/temperature_scaling/blob/ce1154ec7d5235eee046f28875c3dd8421f11d45/temperature_scaling.py#L23-L60) divides logits before softmax. The notebook uses an independent grid search on CPU. [Lakshminarayanan et al.](https://arxiv.org/abs/1612.01474) motivate averaging class probabilities across independent runs. [Ovadia et al.](https://arxiv.org/abs/1906.02530) motivate rechecking uncertainty after an input shift. The 4 × 4 averaging experiment is our own. [Geifman and El-Yaniv](https://arxiv.org/abs/1705.08500) describe selective classification. Our empirical coverage comparison provides no population risk guarantee.
- [uncertainty.json](uncertainty.json) records the Regression shortlist from techniques. [GEDI-BDL](https://github.com/langnico/GEDI-BDL/tree/d9f91db73dabfa8ff930194279839cec01a31132) illustrates ensembles for continuous heights. [Calibrated spatial uncertainty](https://github.com/dpjohnsoiu/calibrated-spatial-uq/tree/90bf204ecf75a8f933303fd7a4c9a47dc12facf2) addresses spatial prediction intervals. Neither supplies classification results, code or weights to the lab. We did not reproduce either regression workflow.

### Reference run

On 2026-12-23 the complete [notebook](../notebooks/uncertainty.ipynb) took 120 seconds via nbconvert on an Apple M1 Pro CPU with two PyTorch threads. The timed analysis took 103 seconds including the 94,658,721-byte download. Packages were already installed in a fresh Python 3.12.11 environment with PyTorch 2.16.0, NumPy 2.5.5, Pillow 13.0.0 and Matplotlib 3.11.2. A cached script run gave the same scores and four byte-identical plots. Independent Colab verification and GPU timings remain pending. Ask a reviewer to record device, elapsed time, split digest, fitted temperature, test scores and queue counts on a fresh runtime.

The chapter 1 RGB archive SHA-256 is b4f5b234ecb7d7ff9c6cddb046543b4717c53fd6e9815be6c0e80cc614f51b90. Shuffle sorted filenames within sorted classes using one NumPy default_rng(42). Take zero-based half-open slices [0,100), [120,270) and [270,470) for training, calibration and test. Shuffle each assembled split in that order using the same generator. The ordered rows excluding the header hash to c970650dbb610f31e9cf845b494294aadb0e1ab9141dd2b0b29b747bd04590a5. All 4,500 paths are distinct. Training matches the first classification notebook. The calibration and test sets exclude that notebook’s current validation and test images. Earlier development pilots may have used some of the same tiles. There is no geographic holdout.

Train at seeds 42, 7 and 123 for 30 epochs each. Fit the first model’s temperature by calibration cross-entropy on 376 settings from 0.25 through 4 in steps of 0.01. At 0.86 the loss dropped from 0.6179 to 0.6094. Average unscaled probabilities for the ensemble. The paired stress test uses non-overlapping 4 × 4 average pooling then bilinear resizing with align_corners=False. For ECE use ten equal-width probability bins, inclusive lower ends and 1 in the final bin.

| Input and method | Correct / 2,000 | ECE (points) | NLL | Errors in 400 reviews | Errors left in 1,600 |
|---|---:|---:|---:|---:|---:|
| Original single | 1,544 | 3.82 | 0.6360 | 229 | 227 |
| Original scaled | 1,544 | 1.86 | 0.6292 | 226 | 230 |
| Original ensemble | 1,561 | 4.32 | 0.6193 | 228 | 211 |
| Reduced single | 712 | 36.43 | 3.2100 | 339 | 949 |
| Reduced scaled | 712 | 40.56 | 3.6111 | 335 | 953 |
| Reduced ensemble | 687 | 38.93 | 3.3119 | 337 | 976 |

Recomputed the split, all six sets of metrics and every queue row separately using NumPy and cached predictions. Queue indices refer to the shuffled test tensor. They omit label-bearing filenames. The opening images are SeaLake_2476, HerbaceousVegetation_2131 and AnnualCrop_2452. The detail comparison uses HerbaceousVegetation_940. These examples illustrate outcomes chosen after the audit. For the exercise, the ensemble sent 119 errors to review at a budget of 200, leaving 320 among 1,800.

### Checking the confidence examples

Using the saved probabilities from the reference run, select ensemble scores in [0.95, 0.96). The mean was 95.57% and 68 of 70 matched EuroSAT. The networks assigned Residential 95.03%, 94.72% and 95.94% on test tile 625, with ensemble mean 95.23%. The opening examples were deliberately selected to illustrate different outcomes.

For the fixed-group comparison, select first-network scores in [0.8, 0.9) **after** temperature scaling. Reuse this mask on the original scores, adjusted scores and reference matches. The 277 tiles averaged 79.98% before scaling and 85.41% afterwards. The predicted labels were unchanged and 236 matched EuroSAT. The plotted bins instead group each method by its own scores.
