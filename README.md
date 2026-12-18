# Road Damage Detection and Classification (RDD2022)

A university Deep Learning project using YOLO object detection to locate and classify road damage into the three classes provided by the current dataset:

- **0 — Pothole**
- **1 — Crack**
- **2 — Manhole**

## Dataset setup

The current dataset has three classes: `0=Pothole`, `1=Crack`, and `2=Manhole`. The processed Train/Validation/Test splits are stored in the team's shared Google Drive folder, not in GitHub. Follow [the shared Google Drive and Colab setup guide](docs/DATASET_COLAB_SETUP.md) before running the notebooks.

## Team workspace — start here

Each member has a separate branch and a notebook ready to open in Google Colab. Open only your assigned notebook and work on your own branch.

| Member | Responsibility | Branch | Open notebook in Colab |
|---|---|---|---|
| **Farouq Omar** | YOLO model, transfer learning, training experiments, final prediction demo | `feature/yolo-training` | [Open YOLO Training](https://colab.research.google.com/github/FarouqOmar8/Road-Damage-Detection/blob/feature/yolo-training/notebooks/03_yolo_training.ipynb) |
| **Sewar Hussain Alomoush** | Dataset inspection, annotation checks, preprocessing, and data splits | `feature/data-preparation` | [Open Dataset Preparation](https://colab.research.google.com/github/FarouqOmar8/Road-Damage-Detection/blob/feature/data-preparation/notebooks/01_dataset_preparation.ipynb) |
| **Baker Qaies Bker AbuRasAlmadani** | Data augmentation experiments and before/after visualizations | `feature/augmentation-study` | [Open Augmentation Study](https://colab.research.google.com/github/FarouqOmar8/Road-Damage-Detection/blob/feature/augmentation-study/notebooks/02_augmentation_study.ipynb) |
| **Mohammad Qalawi** | Model evaluation, metrics, confusion matrix, and error analysis | `feature/model-evaluation` | [Open Model Evaluation](https://colab.research.google.com/github/FarouqOmar8/Road-Damage-Detection/blob/feature/model-evaluation/notebooks/04_model_evaluation.ipynb) |

### How each member should work

1. Accept the GitHub collaborator invitation.
2. Sign in to GitHub and Google Colab using the account that has access to this private repository.
3. Open the Colab link in the table for your name.
4. Connect Google Drive when the notebook asks.
5. Work only in your assigned notebook and branch.
6. When ready, use **File → Save a copy in GitHub**. Choose this repository and your assigned branch. Keep the notebook path and filename unchanged.
7. Tell the team what you completed and what is ready for review.

**Important:** Colab runtimes are separate for each member. Google Drive is where the shared dataset and large model files live; GitHub is where code and notebooks are version-controlled. A notebook link does not share a running GPU session.

## Team responsibilities

### Farouq Omar — Model development
- Select and configure the YOLO detector.
- Run baseline training using verified data.
- Run a controlled experiment using the augmentation selected by Baker.
- Record model version, settings, and training results.
- Save best model weights to the shared Google Drive.
- Build the final prediction demo.

### Sewar Hussain Alomoush — Dataset preparation
- Inspect the actual RDD2022 folder structure and image/annotation counts.
- Identify the annotation format and verify class IDs.
- Check missing images, missing labels, and invalid bounding boxes.
- Prepare reproducible train/validation splits.
- Convert labels to YOLO format only if required.
- Verify the final `data.yaml` and sample bounding boxes.

### Baker Qaies Bker AbuRasAlmadani — Data augmentation
- Test brightness, contrast, HSV, horizontal flip, scaling, translation, and conservative rotation.
- Inspect original and augmented images side by side.
- Confirm bounding boxes remain aligned after geometric transformations.
- Recommend a small, realistic augmentation setup for training.
- Do not augment validation or test images.

### Mohammad Qalawi — Evaluation
- Evaluate baseline and improved models on the same labelled split.
- Report actual Precision, Recall, F1-score, mAP@50, and mAP@50–95.
- Generate confusion matrix and precision-recall plots where supported.
- Inspect false positives and false negatives.
- Compare results without assuming augmentation improves performance.

## Work order

1. Sewar verifies the dataset, labels, class mapping, and splits.
2. Baker tests augmentation on verified training samples.
3. Farouq runs baseline and improved YOLO experiments.
4. Mohammad evaluates both checkpoints on the same validation split.
5. Everyone contributes their own results to the final report.

## Repository layout

```text
notebooks/
  01_dataset_preparation.ipynb
  02_augmentation_study.ipynb
  03_yolo_training.ipynb
  04_model_evaluation.ipynb
src/
configs/
docs/
README.md
requirements.txt
```

## Data and model storage

- Keep the original and processed RDD2022 data in the team's shared Google Drive.
- Keep large model weights such as `best.pt` in Google Drive.
- Do not commit datasets, large weights, credentials, Kaggle API tokens, or passwords to GitHub.
- Commit code, notebooks, configuration files, documentation, and small approved result figures only.

## Important technical rules

- Inspect the actual RDD2022 copy before assuming its annotation format.
- Do not train until class IDs and bounding boxes are verified.
- Do not apply data augmentation to validation or test data.
- Keep the same data split when comparing experiments.
- Do not add Dropout blindly to a YOLO detector; choose regularization techniques supported by the selected detection architecture and verify their effect experimentally.

## Detailed instructions

- [Arabic getting-started guide](docs/START_HERE_AR.md)
- [Detailed team work plan](docs/TEAM_WORK_PLAN.md)
- [Pull request checklist](.github/pull_request_template.md)
