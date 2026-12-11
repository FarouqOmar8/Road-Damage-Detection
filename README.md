# Road Damage Detection and Classification (RDD2022)

A university Deep Learning project that uses YOLO object detection to locate road damage and classify it into four categories:

- D00 — Longitudinal cracks
- D10 — Transverse cracks
- D20 — Alligator cracks
- D40 — Potholes

## Team responsibilities

| Member | Main responsibility | Notebook |
|---|---|---|
| Farouq Omar | YOLO model, transfer learning, training experiments, and prediction demo | `03_yolo_training.ipynb` |
| Sewar Hussain Alomoush | Dataset inspection, annotation validation, preprocessing, and data splitting | `01_dataset_preparation.ipynb` |
| Baker Qaies Bker AbuRasAlmadani | Data augmentation experiments and visual comparisons | `02_augmentation_study.ipynb` |
| Mohammad Qalawi | Evaluation metrics, confusion matrix, and error analysis | `04_model_evaluation.ipynb` |

## Tools

- **Google Colab:** run notebooks and GPU training.
- **Google Drive:** store the dataset, processed data, and large model weights.
- **GitHub:** version control for code, notebooks, configuration, documentation, and small result images.

## Repository layout

```text
notebooks/   Team notebooks, one per workstream
src/         Reusable Python modules
configs/     Dataset and augmentation configuration
docs/        Team plan and getting-started guide
.github/     Pull request template
```

## Important dataset checks

Before training, inspect the exact RDD2022 copy and verify:

1. Folder structure and available image files.
2. Annotation format and class IDs.
3. Bounding-box validity and image/label matching.
4. Which splits have ground-truth labels.

Do not assume that annotations are already in YOLO format. Do not use an unlabelled test split to calculate metrics.

## Experiment plan

1. Prepare and validate the dataset.
2. Run a baseline YOLO training experiment.
3. Select suitable augmentation based on visual checks.
4. Run an improved experiment using the selected augmentation.
5. Compare both experiments on the same held-out validation data.
6. Demonstrate predictions on unseen road images.

Use the same data split and evaluation settings when comparing experiments. Do not apply augmentation to validation or test data.

## Data and model storage

Do **not** commit the full RDD2022 dataset, large model weights (`.pt`, `.pth`), credentials, Kaggle API tokens, or private Drive links. Keep large assets in the team's shared Google Drive folder. Commit only small, approved visual results.

## Getting started

Read [START_HERE_AR.md](docs/START_HERE_AR.md) and [TEAM_WORK_PLAN.md](docs/TEAM_WORK_PLAN.md) before editing the notebooks.
