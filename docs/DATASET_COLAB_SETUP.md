# Shared Dataset Setup (Google Drive + Colab)

## Prepared dataset

The supplied archive contains 2,009 images at 640x360 and 4,737 source object annotations. The ready-to-train YOLO split contains 4,736 usable boxes because one zero-height box in `vlcsnap-00058.txt` was excluded. The original archive remains unchanged.

Classes:
- `0: pothole`
- `1: crack`
- `2: manhole`

## Capture-session split

Images were assigned by capture session, not randomly by individual frame. Timestamped images were sorted by timestamp and grouped together until a gap greater than 10 minutes. Sequential `vlcsnap-000xx` images stayed together.

| Split | Images | Share |
|---|---:|---:|
| Train | 1,368 | 68.1% |
| Validation | 282 | 14.0% |
| Test | 359 | 17.9% |

See `Processed/split_manifest.csv` for the exact image assignment and `Processed/class_distribution.csv` for instance counts. One zero-height YOLO box was excluded from the prepared labels. The original polygon labels contain 45 rows with out-of-range coordinates (92 coordinate values total); use the prepared YOLO labels unless the raw polygons have been reviewed.

## Google Drive folder

Create a shared folder called `RDD2022_Project`. Upload the four split packages and extract each archive into the root of that folder:

- `RDD2022_Train.zip`
- `RDD2022_Val.zip`
- `RDD2022_Test.zip`
- `RDD2022_Setup_and_Metadata.zip`

The archives create this structure:

```text
RDD2022_Project/
  Processed/
    images/train/
    images/val/
    images/test/
    labels/train/
    labels/val/
    labels/test/
    split_manifest.csv
    class_distribution.csv
    dataset_audit.json
    README_DATASET.md
  configs/
    data.yaml
```

Share the `RDD2022_Project` Drive folder with each collaborator's Google account as Editor. Each collaborator should open Shared with me and add a shortcut to My Drive. GitHub repository visibility does not grant access to Google Drive.

Upload the four ZIP files into this folder. Then, from Colab, mount Drive and extract every archive into the same project root (not into `Processed`).

## Extract and connect in Colab

```python
from google.colab import drive
drive.mount('/content/drive')

from pathlib import Path
from zipfile import ZipFile
PROJECT_DIR = Path('/content/drive/MyDrive/RDD2022_Project')
ZIP_NAMES = [
    'RDD2022_Train.zip',
    'RDD2022_Val.zip',
    'RDD2022_Test.zip',
    'RDD2022_Setup_and_Metadata.zip',
]
for name in ZIP_NAMES:
    zip_path = PROJECT_DIR / name
    if not zip_path.exists():
        raise FileNotFoundError(f'Upload {name} to {PROJECT_DIR} first')
    with ZipFile(zip_path) as archive:
        archive.extractall(PROJECT_DIR)

DATA_YAML = PROJECT_DIR / 'configs' / 'data.yaml'
assert DATA_YAML.exists(), f'Missing: {DATA_YAML}'
```

Use the same dataset YAML for all experiments:

```python
from ultralytics import YOLO
model = YOLO('yolo11n.pt')
model.train(data=str(DATA_YAML), epochs=50, imgsz=640)
```

Every collaborator has a separate Colab runtime, but all can read the same shared Drive dataset. Do not augment validation or test images, do not change the fixed split, and do not upload datasets or model weights to GitHub.
