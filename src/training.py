"""YOLO training helpers.

Keep experimental settings explicit and record every run. Confirm the dataset
configuration and class mapping before starting a long training job.
"""


def validate_training_inputs(data_yaml: str, model_name: str) -> None:
    """Basic checks before creating a YOLO model."""
    from pathlib import Path

    config_path = Path(data_yaml)
    if not config_path.is_file():
        raise FileNotFoundError(f"Dataset YAML was not found: {config_path}")
    if not model_name.strip():
        raise ValueError("model_name must not be empty")
