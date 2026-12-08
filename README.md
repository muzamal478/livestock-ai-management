
# Livestock AI Management Platform
## Machine Learning Package

A machine learning package for poultry disease detection
and chicken breed suitability recommendation.

---

## 1. Project Overview

This project contains two trained machine learning models:

1. Disease Detection
2. Breed Recommendation

The package includes trained model artifacts, model metadata,
datasets, evaluation information, and reusable Python inference
code.

The models are designed to support poultry management decisions.

---

## 2. Project Features

### A. Disease Detection

Architecture: EfficientNet-B0

The model classifies an uploaded chicken image into four classes:

- Coccidiosis
- Healthy
- New Castle Disease
- Salmonella

Input:
- Chicken image

Output:
- Predicted disease class
- Prediction confidence
- Confidence scores for all classes

### B. Breed Recommendation

Architecture:
- Scikit-learn Pipeline
- OrdinalEncoder
- HistGradientBoostingRegressor

The model predicts suitability scores for chicken breeds based
on farm conditions.

Input:
- Production goal
- Housing system
- Climate class
- Average temperature
- Relative humidity

Output:
- Ranked breed recommendations
- Predicted suitability percentages

The recommendation model currently covers 18 chicken breeds.

---

## 3. Project Structure

livestock/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── client-ml-package/
│   ├── models/
│   │   ├── breed-recommendation/
│   │   └── disease-detection/
│   │
│   ├── datasets/
│   │   ├── disease-images/
│   │   ├── disease-splits.csv
│   │   └── breed-training-table.csv
│   │
│   └── docs/
│       ├── breed-data-dictionary.md
│       └── reports/
│
├── notebooks/
│   └── Livestock_Final_Demo.ipynb
│
└── src/
    ├── __init__.py
    ├── config.py
    ├── disease_detection.py
    ├── breed_recommendation.py
    └── validate_project.py

---

## 4. Model Artifacts

### Breed Recommendation

File:
models/breed-recommendation/model.joblib

Metadata:
models/breed-recommendation/artifact-metadata.json

Version:
v20261109T121645Z

Evaluation:
- MAE: 0.0665
- RMSE: 0.0782

Note:
The held-out evaluation uses synthetic rows and measures
agreement with recorded assumption rules.

### Disease Detection

File:
models/disease-detection/model.joblib

Metadata:
models/disease-detection/artifact-metadata.json

Version:
v20261112T171531Z

Architecture:
EfficientNet-B0

Image size:
224 x 224

Reported test accuracy:
98.28%

Reported class F1 scores:
- Coccidiosis: 0.9915
- Healthy: 0.9722
- New Castle Disease: 0.9818
- Salmonella: 0.9831

The reported evaluation metrics are dataset evaluation
results and are not guarantees for individual images.

---

## 5. Dataset Information

### Disease Dataset

Source:
Kaggle - allandclive/chicken-disease-1

Number of images:
8,067

The dataset includes image split information for training,
validation, and testing.

### Breed Dataset

File:
breed-training-table.csv

Number of records:
7,992

Number of features:
36

Number of chicken breeds:
18

Geographic coverage:
12 Pakistani farm locations.

Climate information:
NASA POWER climate data.

---

## 6. Environment Requirements

Recommended:
- Python 3.11 or a compatible tested environment
- NumPy
- Pandas
- Scikit-learn 1.9.1
- Joblib
- PyTorch
- Torchvision
- Pillow

The serialized model artifacts should be loaded with
compatible library versions.

Google Colab can be used for the demonstration.

---

## 7. Google Colab Setup

1. Upload the complete livestock project folder to Google Drive.
2. Open Google Colab.
3. Create a new notebook.
4. Mount Google Drive:

from google.colab import drive
drive.mount('/content/drive')

5. Set the project directory:

import os
import sys

PROJECT_ROOT = "/content/drive/MyDrive/livestock"

os.chdir(PROJECT_ROOT)
sys.path.insert(0, PROJECT_ROOT)

6. Install the project dependencies if required:

!pip install -r requirements.txt

7. Validate project files:

from src.validate_project import validate_project

validate_project()

8. Load the two models using the provided Python classes.

---

## 8. Disease Detection Usage

from src.disease_detection import DiseaseDetector

detector = DiseaseDetector()

result = detector.predict("chicken.jpg")

print(result["predicted_disease"])
print(result["confidence"])
print(result["all_predictions"])

The image must be accessible at the supplied file path.

---

## 9. Breed Recommendation Usage

from src.breed_recommendation import BreedRecommender

recommender = BreedRecommender()

results = recommender.recommend(
    production_goal="dual",
    housing_system="free_range",
    climate_class="hot_arid",
    temperature_mean_c=30.0,
    relative_humidity_mean_pct=50.0,
    top_n=5
)

print(results)

Allowed production goals:
- eggs
- meat
- dual

Allowed housing systems:
- cage
- barn
- free_range

Allowed climate classes:
- hot_arid
- hot_humid
- temperate

---

## 10. Running the Project

Run from the livestock project root.

Validate files:

python -m src.validate_project

For interactive demonstration, open:

notebooks/Livestock_Final_Demo.ipynb

Run notebook cells in order.

---

## 11. Important Limitations

1. Disease predictions are model outputs, not veterinary diagnoses.
2. Breed suitability scores are estimates, not guaranteed
   production outcomes.
3. Breed evaluation was conducted on synthetic evaluation rows
   and reflects agreement with recorded assumptions.
4. Model results depend on input quality and compatibility
   between the saved model and installed libraries.
5. Only chicken species are currently covered by these models.

---

## 12. Model Version Information

Breed Recommendation:
v20261109T121645Z

Disease Detection:
v20261112T171531Z

These are the versions recorded in the supplied model metadata.

---

## 13. Credits and Data Sources

Disease dataset:
Kaggle - allandclive/chicken-disease-1

Climate data:
NASA POWER

Model artifacts:
Provided with this Livestock ML package.

Refer to the original dataset licenses and source documentation
before redistributing datasets or images.

---

## 14. Troubleshooting

FileNotFoundError:
Check the project root and model file paths.

ImportError:
Check that dependencies are installed and the project root
is added to Python's import path.

Model loading errors:
Check compatible PyTorch and Scikit-learn versions.

Image errors:
Check that the uploaded image is readable and supported.

Prediction errors:
Check the model input shape and feature order.

---

## 15. Project Status

- Trained model artifacts: supplied
- Disease model loading: previously tested
- Disease image prediction: previously tested
- Breed model loading: previously tested
- Breed recommendation prediction: previously tested
- Combined reusable Python package: requires final testing