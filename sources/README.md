# Chapter sources

The JSON files here are filtered, reformatted extracts of the [techniques](https://github.com/satellite-image-deep-learning/techniques) README and reproducibility CSV, distributed under the accompanying Apache 2.0 [licence](LICENSE). Each file records the exact source commit, section, filter, line numbers and matched assessments.

Refresh a shortlist from a local techniques checkout using the command in the course README. The extractor reads committed files at HEAD. It retains unmatched bullets with empty assessments and multiple matches for review. Inspect changes before replacing a shortlist. Never automatically rewrite the published lesson from these records.

## Classification evidence

- [EuroSAT authors](https://github.com/phelber/EuroSAT) and [paper](https://doi.org/10.1109/JSTARS.2019.2918242) support the class count, sensor and task. The notebook checks the [RGB archive](https://zenodo.org/records/7711810) by SHA-256 before reading any images. The image licence is included with the chapter assets.
- classification.json contains three code references. The canturan10 example was selected for discussing how to reproduce a split. Its accuracy is not a course result. The other two have unclear training environments.
- [PyTorch tutorial](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html) covers feature extraction and fine-tuning. The course CNN trains from scratch.

## Pilot record

On 2026-12-20, a fresh local CPU notebook run on Apple silicon took 35 seconds including download. Python 3.12.11, torch 2.16.0, torchvision 0.29.2, numpy 2.5.5 and matplotlib 3.11.2. The archive was about 90 MiB. The runner reported 767 MB maximum resident size. This is a local observation, not a Colab resource guarantee.

The initial model struggled with several classes. After adding batch normalization, the final evaluation reserved the last 30 shuffled filenames per class, disjoint from the development evaluation. The saved split.csv SHA-256 was cefe19ef1244757491902db893c6048c052b6fe467681ccca2ccc46feea91c11. The fixed sixth epoch reached 43.5% validation accuracy. Test accuracy was 41% versus 10% for the constant predictor. The three plots in images/classification are notebook outputs in cell order. Check these against the same run whenever refreshing them.

Independent review and a fresh Colab run are pending. Record reviewer time and any corrections before expanding to subsequent chapters.
