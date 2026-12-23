# Lorries in adjacent lanes

The [aerial photograph](lorries.jpg) comes from the 2024 high-resolution orthophoto of the Netherlands, © Samenwerkingsverband Beeldmateriaal, via [PDOK](https://www.pdok.nl/-/nu-hoge-resolutie-luchtfoto-2024-bij-pdok), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

We saved the [PDOK WMS response](https://service.pdok.nl/hwh/luchtfotorgb/wms/v1_0?service=WMS&version=1.3.0&request=GetMap&layers=2024_orthoHR&styles=&crs=EPSG%3A28992&bbox=102726.65%2C425712.58%2C102762.49%2C425748.42&width=448&height=448&format=image%2Fjpeg) as supplied. The 448 × 448 image covers a 35.84 m square near Dordrecht at 8 cm per pixel in EPSG:28992. The lab adds RF-DETR-Seg masks and fitted boxes to the figure. No independent vehicle labels are available.

The [aircraft attribution](../dataset-creation/ATTRIBUTION.md#aircraft-annotation-example) covers the separate Hayward example.
