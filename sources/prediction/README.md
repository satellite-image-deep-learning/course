# Prediction lab inputs

These are course model outputs for replaying the merge steps without training. The lab downloads the original references separately. No source scenes, annotations or model weights are stored here.

- `aircraft.json` holds Faster R-CNN detections from the [aircraft lab](../../notebooks/object-detection.ipynb) in the chapter’s split order, keyed by `image_id`. For each 384 × 384 input, `whole` contains scene boxes. The four `windows` start at (0, 0), (0, 160), (160, 0) and (160, 160) in (column, row) order. Rows are local x1, y1, x2, y2 and confidence at or above 0.10. Normal detector NMS is enabled. For research use with [NWPU VHR-10](https://gcheng-nwpu.github.io/). See the [credits and references](../../object-detection.qmd).
- `fields.npz` holds float32 softmax scores from the [fields lab](../../notebooks/instance-segmentation.ipynb) for test chip g0_00001_7. Channels are background, interior and boundary. `whole` is C × H × W. Other arrays add a leading window axis in row-major order. Windows are 128 pixels wide with strides of 128 (`bare`), 64 (`overlap`) and 96 (`less`). The padded grid starts half the overlap outside the original array. Contains modified Copernicus Sentinel data (2022) via [Fields of The World](https://fieldsofthe.world/). See [source credits](../../images/instance-segmentation/ATTRIBUTION.md).

Codex assisted with generating and testing these outputs.
