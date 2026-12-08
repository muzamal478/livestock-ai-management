import json
import torch  # type: ignore[reportMissingImports]

from PIL import Image
from torchvision import models, transforms  # type: ignore[reportMissingImports]

from src.config import (
    DISEASE_MODEL_PATH,
    DISEASE_METADATA_PATH,
    IMAGE_SIZE,
    IMAGE_MEAN,
    IMAGE_STD,
    DISEASE_CLASSES,
)


class DiseaseDetector:

    def __init__(self):
        self.device = torch.device(
            "cuda" if torch.cuda.is_available() else "cpu"
        )

        self.classes = DISEASE_CLASSES
        self.model = None

        self.transform = transforms.Compose([
            transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=IMAGE_MEAN,
                std=IMAGE_STD
            ),
        ])

        self.load_metadata()
        self.load_model()

    def load_metadata(self):
        if DISEASE_METADATA_PATH.exists():
            with open(
                DISEASE_METADATA_PATH,
                "r",
                encoding="utf-8"
            ) as file:
                metadata = json.load(file)

            self.classes = metadata.get(
                "class_mapping",
                self.classes
            )

    def load_model(self):

        if not DISEASE_MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Disease model not found: {DISEASE_MODEL_PATH}"
            )

        self.model = models.efficientnet_b0(weights=None)

        self.model.classifier[1] = torch.nn.Linear(
            self.model.classifier[1].in_features,
            len(self.classes)
        )

        checkpoint = torch.load(
            DISEASE_MODEL_PATH,
            map_location=self.device,
            weights_only=True
        )

        if isinstance(checkpoint, dict) and "state_dict" in checkpoint:
            checkpoint = checkpoint["state_dict"]

        self.model.load_state_dict(checkpoint)

        self.model.to(self.device)
        self.model.eval()

    def predict(self, image_path):

        image = Image.open(image_path).convert("RGB")

        image_tensor = self.transform(image)
        image_tensor = image_tensor.unsqueeze(0).to(self.device)

        with torch.no_grad():
            outputs = self.model(image_tensor)

            probabilities = torch.softmax(
                outputs, dim=1
            )[0]

        predicted_index = int(
            torch.argmax(probabilities).item()
        )

        return {
            "disease": self.classes[predicted_index],
            "confidence": round(
                probabilities[predicted_index].item() * 100,
                2
            ),
            "all_predictions": {
                name: round(probabilities[i].item() * 100, 2)
                for i, name in enumerate(self.classes)
            }
        }