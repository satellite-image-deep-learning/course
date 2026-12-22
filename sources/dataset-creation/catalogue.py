"""Rebuild the planning CSV. Requires requests, pyproj and shapely."""
import csv
from datetime import date
from pathlib import Path

import requests
from pyproj import Transformer
from shapely.geometry import box, shape

# Chosen survey centres in metres, EPSG:32610
sites = {
    "Shasta": (556550, 4512330),
    "Oroville": (634010, 4380200),
    "Folsom": (665520, 4289520),
    "Berryessa": (568450, 4272460),
    "San Luis": (666260, 4103500),
    "Millerton": (796280, 4101720),
}
to_lonlat = Transformer.from_crs(32610, 4326, always_xy=True)
endpoint = "https://planetarycomputer.microsoft.com/api/stac/v1/search"


def select(site, year):
    x, y = sites[site]
    bounds = to_lonlat.transform_bounds(x-800, y-800, x+800, y+800)
    query = {
        "collections": "sentinel-2-l2a",
        "bbox": ",".join(map(str, bounds)),
        "datetime": f"{year}-06-01/{year}-07-10",
        "limit": 100,
    }
    response = requests.get(endpoint, params=query, timeout=60)
    response.raise_for_status()
    result = response.json()
    if any(link["rel"] == "next" for link in result["links"]):
        raise ValueError("More results available. Paginate before selecting.")
    options = []
    for item in result["features"]:
        captured = date.fromisoformat(item["properties"]["datetime"][:10])
        cloud = item["properties"]["eo:cloud_cover"]
        if cloud >= 10 or "_T10" not in item["id"]:
            continue
        if shape(item["geometry"]).covers(box(*bounds)):
            age = abs((captured - date(year, 6, 12)).days)
            options.append((age, cloud, item["id"], captured))
    if not options:
        raise ValueError(f"No suitable item for {site} in {year}")
    _, cloud, item_id, captured = min(options)
    return site, captured, item_id, round(cloud, 3), x, y


if __name__ == "__main__":
    rows = [select(site, year) for site in sites for year in (2022, 2023, 2024)]
    with Path("observations.csv").open("w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["site", "date", "item", "cloud_pct", "x", "y"])
        writer.writerows(rows)
