
# -*- coding: utf-8 -*-

"""
=========================================================
LIVESTOCK MANAGEMENT PLATFORM
Project Validation Module
=========================================================

Purpose:
This module validates the complete Livestock ML project.

It checks:
1. Project directory structure
2. Trained model files
3. Model metadata files
4. Dataset files
5. Documentation files
6. Required Python modules

Usage:
Run from the project root directory:

    python -m src.validate_project

=========================================================
"""

import json
from pathlib import Path


# =========================================================
# SECTION 1: PROJECT PATH CONFIGURATION
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

ML_PACKAGE = PROJECT_ROOT / "client-ml-package"

MODELS_DIR = ML_PACKAGE / "models"

DATASETS_DIR = ML_PACKAGE / "datasets"

DOCS_DIR = ML_PACKAGE / "docs"

SRC_DIR = PROJECT_ROOT / "src"


# =========================================================
# SECTION 2: REQUIRED PROJECT FILES
# =========================================================

REQUIRED_FILES = [

    # Breed recommendation model
    MODELS_DIR / "breed-recommendation" / "model.joblib",

    MODELS_DIR / "breed-recommendation" / "artifact-metadata.json",

    # Disease detection model
    MODELS_DIR / "disease-detection" / "model.joblib",

    MODELS_DIR / "disease-detection" / "artifact-metadata.json",

    # Datasets
    DATASETS_DIR / "breed-training-table.csv",

    DATASETS_DIR / "disease-splits.csv",

    # Documentation
    DOCS_DIR / "breed-data-dictionary.md",

    # Python source files
    SRC_DIR / "__init__.py",

    SRC_DIR / "config.py",

    SRC_DIR / "disease_detection.py",

    SRC_DIR / "breed_recommendation.py",

    SRC_DIR / "validate_project.py",

    # Main project files
    PROJECT_ROOT / "README.md",

    PROJECT_ROOT / "requirements.txt",

    PROJECT_ROOT / "Livestock_Final_Demo.ipynb"
]


# =========================================================
# SECTION 3: REQUIRED DIRECTORIES
# =========================================================

REQUIRED_DIRECTORIES = [

    ML_PACKAGE,

    MODELS_DIR,

    MODELS_DIR / "breed-recommendation",

    MODELS_DIR / "disease-detection",

    DATASETS_DIR,

    DATASETS_DIR / "disease-images",

    DOCS_DIR,

    DOCS_DIR / "reports",

    SRC_DIR
]


# =========================================================
# SECTION 4: VALIDATE DIRECTORIES
# =========================================================

def validate_directories():

    print("\n" + "=" * 60)
    print("SECTION 1: DIRECTORY VALIDATION")
    print("=" * 60)

    missing = []

    for directory in REQUIRED_DIRECTORIES:

        if directory.is_dir():

            print(f"[OK] {directory.relative_to(PROJECT_ROOT)}")

        else:

            print(f"[MISSING] {directory.relative_to(PROJECT_ROOT)}")

            missing.append(directory)

    return missing


# =========================================================
# SECTION 5: VALIDATE FILES
# =========================================================

def validate_files():

    print("\n" + "=" * 60)
    print("SECTION 2: FILE VALIDATION")
    print("=" * 60)

    missing = []

    for file_path in REQUIRED_FILES:

        if file_path.is_file():

            print(f"[OK] {file_path.relative_to(PROJECT_ROOT)}")

        else:

            print(f"[MISSING] {file_path.relative_to(PROJECT_ROOT)}")

            missing.append(file_path)

    return missing


# =========================================================
# SECTION 6: VALIDATE JSON METADATA
# =========================================================

def validate_metadata():

    print("\n" + "=" * 60)
    print("SECTION 3: MODEL METADATA VALIDATION")
    print("=" * 60)

    metadata_files = [

        MODELS_DIR / "breed-recommendation" / "artifact-metadata.json",

        MODELS_DIR / "disease-detection" / "artifact-metadata.json"
    ]

    errors = []

    for metadata_path in metadata_files:

        if not metadata_path.is_file():

            continue

        try:

            with open(metadata_path, "r", encoding="utf-8") as file:

                metadata = json.load(file)

            if not isinstance(metadata, dict):

                raise ValueError("Metadata must contain a JSON object.")

            print(
                f"[OK] Valid JSON: "
                f"{metadata_path.name}"
            )

        except (json.JSONDecodeError, OSError, ValueError) as error:

            print(
                f"[ERROR] {metadata_path.name}: {error}"
            )

            errors.append(metadata_path)

    return errors


# =========================================================
# SECTION 7: VALIDATE BREED DATASET
# =========================================================

def validate_breed_dataset():

    print("\n" + "=" * 60)
    print("SECTION 4: BREED DATASET VALIDATION")
    print("=" * 60)

    dataset_path = DATASETS_DIR / "breed-training-table.csv"

    if not dataset_path.is_file():

        print("[ERROR] Breed dataset not found.")

        return False

    try:

        import pandas as pd

        data = pd.read_csv(dataset_path)

        print("[OK] Breed dataset loaded successfully.")

        print("Dataset shape:", data.shape)

        print("Dataset columns:", len(data.columns))

        if data.empty:

            print("[ERROR] Breed dataset is empty.")

            return False

        return True

    except Exception as error:

        print("[ERROR] Could not read breed dataset:", error)

        return False


# =========================================================
# SECTION 8: VALIDATE DISEASE DATASET
# =========================================================

def validate_disease_dataset():

    print("\n" + "=" * 60)
    print("SECTION 5: DISEASE DATASET VALIDATION")
    print("=" * 60)

    splits_path = DATASETS_DIR / "disease-splits.csv"

    images_dir = DATASETS_DIR / "disease-images"

    if not splits_path.is_file():

        print("[ERROR] Disease splits CSV not found.")

        return False

    if not images_dir.is_dir():

        print("[ERROR] Disease images directory not found.")

        return False

    try:

        import pandas as pd

        splits = pd.read_csv(splits_path)

        print("[OK] Disease splits dataset loaded.")

        print("Total image records:", len(splits))

        print("Disease dataset columns:", splits.columns.tolist())

        image_count = sum(
            1 for path in images_dir.rglob("*")
            if path.is_file()
        )

        print("Available image files:", image_count)

        if splits.empty:

            print("[ERROR] Disease splits dataset is empty.")

            return False

        if image_count == 0:

            print("[ERROR] No disease images found.")

            return False

        return True

    except Exception as error:

        print("[ERROR] Disease dataset validation failed:", error)

        return False


# =========================================================
# SECTION 9: RUN COMPLETE PROJECT VALIDATION
# =========================================================

def main():

    print("\n")
    print("=" * 60)
    print("LIVESTOCK MANAGEMENT PLATFORM")
    print("COMPLETE PROJECT VALIDATION")
    print("=" * 60)

    missing_directories = validate_directories()

    missing_files = validate_files()

    metadata_errors = validate_metadata()

    breed_dataset_ok = validate_breed_dataset()

    disease_dataset_ok = validate_disease_dataset()

    # Final report

    print("\n" + "=" * 60)
    print("FINAL VALIDATION REPORT")
    print("=" * 60)

    print("Missing directories:", len(missing_directories))

    print("Missing files:", len(missing_files))

    print("Invalid metadata files:", len(metadata_errors))

    print("Breed dataset valid:", breed_dataset_ok)

    print("Disease dataset valid:", disease_dataset_ok)

    project_valid = (

        len(missing_directories) == 0

        and len(missing_files) == 0

        and len(metadata_errors) == 0

        and breed_dataset_ok

        and disease_dataset_ok
    )

    if project_valid:

        print("\n[SUCCESS] PROJECT STRUCTURE VALIDATED!")

        print("All required files and datasets are available.")

    else:

        print("\n[WARNING] PROJECT VALIDATION INCOMPLETE!")

        print("Please fix the missing or invalid files.")

    print("=" * 60)

    return project_valid


# =========================================================
# SECTION 10: EXECUTION ENTRY POINT
# =========================================================

if __name__ == "__main__":

    main()
