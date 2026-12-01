# Nine-day project plan

This plan is for nine **real working days**. Make each commit after completing and checking the stated work; do not alter commit timestamps.

| Day | Deliverable | Suggested commit message |
| --- | --- | --- |
| 1 | Create the repository, add the project overview, and ignore local data/artifacts. | `chore: initialize reproducible project structure` |
| 2 | Verify dataset download instructions and document dataset provenance/license. | `docs: document dataset setup and provenance` |
| 3 | Review and clean the Custom CNN notebook; record its baseline configuration. | `feat: document custom cnn baseline experiment` |
| 4 | Review the VGG16 notebook and save a concise training/evaluation summary. | `feat: add vgg16 experiment notes` |
| 5 | Review the ResNet50 notebook and record reproducible hyperparameters. | `feat: add resnet50 experiment configuration` |
| 6 | Review the MobileNetV2 notebook and record resource/performance observations. | `feat: add mobilenet experiment notes` |
| 7 | Review the EfficientNetB0 notebook and document its results. | `feat: add efficientnet experiment notes` |
| 8 | Update comparison methodology, tables, and interpretation in `notebooks/Comparison.ipynb`. | `feat: improve cross-model comparison` |
| 9 | Final documentation pass: limitations, reproduction steps, and project cleanup. | `docs: finalize reproducibility guidance` |

Each commit should contain the related notebook or documentation change, not only a timestamp-only change.
