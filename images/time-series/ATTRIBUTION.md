# PASTIS100 figures

Contains modified Copernicus Sentinel data (2018–2019). Source imagery and crop labels are from [PASTIS-R](https://doi.org/10.5281/zenodo.5735646) by Vivien Sainte Fare Garnot and Loic Landrieu, via TorchGeo’s [PASTIS-R-100 subset](https://huggingface.co/datasets/torchgeo/PASTIS-R-100). The data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The course selects dates, stretches RGB for display, aggregates NDVI by crop, applies the reference void mask to predictions and visualises attention from a course-trained network. The architecture diagram is an original course illustration. U-TAE is the [authors’ MIT-licensed implementation](https://github.com/VSainteuf/utae-paps/blob/987874e27a98bb399277f2d55eb010744d26f881/LICENSE).
