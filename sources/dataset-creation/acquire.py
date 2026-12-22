"""Recreate three Folsom Lake windows with rslearn in a separate environment."""
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from subprocess import run

import rasterio
from rasterio.crs import CRS
from rslearn.dataset import Dataset, Window
from rslearn.utils.geometry import Projection
from upath import UPath

# WGS 84 / UTM zone 10N, in metres.
bounds = (665220, 4289220, 665820, 4289820)
sources = json.loads(Path(__file__).with_name("sources.json").read_text())


def acquire(sensor, resolution, bands, dtype):
    root = Path("lake") / sensor
    root.mkdir(parents=True, exist_ok=False)
    options = {"harmonize": True, "sort_by": "eo:cloud_cover"} if sensor == "Sentinel2" else {}
    layer = {
        "type": "raster",
        "band_sets": [{"bands": bands, "dtype": dtype}],
        "data_source": {
            "class_path": "rslearn.data_sources.planetary_computer." + sensor,
            "init_args": options,
            "ingest": False,
            "query_config": {"max_matches": 1},
        },
    }
    (root / "config.json").write_text(json.dumps({"layers": {"image": layer}}, indent=2))
    dataset = Dataset(UPath(root))
    projection = Projection(CRS.from_epsg(32610), resolution, -resolution)
    # rslearn uses global pixel coordinates. Rows increase towards the south.
    left, bottom, right, top = bounds
    pixels = tuple(round(n / resolution) for n in (left, -top, right, -bottom))
    items = [item for item in sources.values() if item["grid_m"] == resolution]
    for item in items:
        start = datetime.fromisoformat(item["date"]).replace(tzinfo=timezone.utc)
        window = Window(
            storage=dataset.storage,
            group="default",
            name=item["date"],
            projection=projection,
            bounds=pixels,
            time_range=(start, start + timedelta(days=1)),
            data_factory=dataset.window_data_storage_factory,
        )
        window.save()

    for step in ("prepare", "materialize"):
        run(["rslearn", "dataset", step, "--root", str(root),
             "--retry-max-attempts", "3"], check=True)
        for item in items:
            folder = root / "windows" / "default" / item["date"]
            metadata = json.loads((folder / "items.json").read_text())
            names = [f["name"] for layer in metadata
                     for group in layer["serialized_item_groups"] for f in group]
            if names != [item["item"]]:
                raise ValueError(f"Check catalogue selection for {folder}: {names}")
            if step == "materialize":
                path = folder / "layers" / "image" / "_".join(bands) / "geotiff.tif"
                with rasterio.open(path) as src:
                    assert src.crs.to_epsg() == 32610 and src.bounds == bounds
                    assert src.res == (resolution, resolution) and src.count == len(bands)
                    assert src.dtypes == (dtype,) * len(bands)
                    print(path, src.shape, src.bounds)


if __name__ == "__main__":
    acquire("Naip", 0.6, ["R", "G", "B"], "uint8")
    acquire("Sentinel2", 10, ["B04", "B03", "B02", "B08"], "uint16")
