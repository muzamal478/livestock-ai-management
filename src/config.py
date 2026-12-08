from pathlib import Path

# Main project directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Machine Learning package directory
ML_PACKAGE = PROJECT_ROOT / "client-ml-package"

# Model directories
BREED_MODEL_DIR = (
    ML_PACKAGE / "models" / "breed-recommendation"
)

DISEASE_MODEL_DIR = (
    ML_PACKAGE / "models" / "disease-detection"
)

# Breed recommendation model files
BREED_MODEL_PATH = BREED_MODEL_DIR / "model.joblib"

BREED_METADATA_PATH = (
    BREED_MODEL_DIR / "artifact-metadata.json"
)

# Disease detection model files
DISEASE_MODEL_PATH = DISEASE_MODEL_DIR / "model.pth"

DISEASE_METADATA_PATH = (
    DISEASE_MODEL_DIR / "artifact-metadata.json"
)

# Dataset directory
DATASET_DIR = ML_PACKAGE / "datasets"

# Breed dataset
BREED_DATASET_PATH = (
    DATASET_DIR / "breed-training-table.csv"
)

# Disease dataset
DISEASE_SPLITS_PATH = (
    DATASET_DIR / "disease-splits.csv"
)

DISEASE_IMAGES_DIR = (
    DATASET_DIR / "disease-images"
)

# Image configuration
IMAGE_SIZE = 224

IMAGE_MEAN = [
    0.485,
    0.456,
    0.406
]

IMAGE_STD = [
    0.229,
    0.224,
    0.225
]