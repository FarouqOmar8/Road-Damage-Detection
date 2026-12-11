# Team Work Plan — RDD2022

## Project goal
Build a YOLO object-detection system that draws a bounding box around visible road damage and predicts one of four classes: D00, D10, D20, or D40.

## 1. Farouq Omar — YOLO model and training
**Main goal:** build and train the detection model.

Tasks:
1. Wait until the dataset and label format are checked.
2. Select a suitable YOLO model and pretrained weights.
3. Train a baseline model with standard settings.
4. Record the model version, seed, image size, batch size, epochs, and learning rate.
5. Train a second model using the selected training-only augmentation settings.
6. Compare runs and save the best checkpoint to Google Drive.
7. Run predictions on unseen road images and display class, box, and confidence.

Deliverables: `03_yolo_training.ipynb`, experiment notes, training plots, best checkpoint in Drive, and demo predictions.

## 2. Sewar Hussain Alomoush — dataset preparation
**Main goal:** make sure the data and labels are correct and ready for YOLO.

Tasks:
1. Download/open the exact RDD2022 copy used by the team.
2. List image and annotation folders and count available files.
3. Identify annotation format (for example, COCO, Pascal VOC, or YOLO).
4. Confirm the four class names and their actual IDs.
5. Check missing images, missing labels, invalid boxes, and unreadable files.
6. Create reproducible train/validation splits without mixing near-duplicate leakage.
7. Convert annotations to YOLO format only if conversion is needed.
8. Create and test `configs/data.yaml` and draw sample ground-truth boxes.

Deliverables: `01_dataset_preparation.ipynb`, verified `data.yaml`, dataset summary, and labelled sample images.

## 3. Baker Qaies Bker AbuRasAlmadani — data augmentation
**Main goal:** test whether realistic image changes help the model generalize.

Tasks:
1. Work only after sample labels and boxes have been verified.
2. Try brightness, contrast, HSV, horizontal flip, scaling, translation, and conservative rotation.
3. Inspect original and transformed images side by side.
4. Confirm boxes remain correctly aligned after geometric transformations.
5. Explore Mosaic and optionally MixUp if supported by the selected YOLO version.
6. Recommend a small set of augmentation settings for Farouq to test.
7. Do not augment validation or test data.

Deliverables: `02_augmentation_study.ipynb`, before/after examples, and augmentation recommendations.

## 4. Mohammad Qalawi — model evaluation
**Main goal:** measure how well the trained models detect each damage class and explain their errors.

Tasks:
1. Evaluate baseline and improved checkpoints using the same labelled split.
2. Record Precision, Recall, F1-score, mAP@50, and mAP@50–95 where supported.
3. Generate a confusion matrix and precision-recall plots where supported.
4. Inspect false positives and false negatives.
5. Compare class-wise performance and summarize strengths/limitations.
6. Do not invent or estimate metrics.

Deliverables: `04_model_evaluation.ipynb`, metrics table, plots, and error-analysis examples.

## Work order
1. Sewar audits the dataset and prepares verified labels and splits.
2. Baker tests augmentations on verified training samples.
3. Farouq runs baseline YOLO training, then the selected improved experiment.
4. Mohammad evaluates both runs using the same evaluation data.
5. Everyone writes their own technical contribution; Farouq combines the final project and demo.

## Shared rules
- Colab is for execution; each person has an independent runtime.
- Drive stores the dataset, processed files, and large model weights.
- GitHub stores source code, notebooks, configs, documentation, and small approved figures.
- Do not commit datasets, large weights, secrets, or private credentials.
- Dropout is not added blindly to a YOLO detector. Focus on suitable augmentation, transfer learning, and controlled regularization experiments.
