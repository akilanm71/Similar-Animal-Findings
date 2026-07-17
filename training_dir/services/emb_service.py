from pathlib import Path
from typing import List

import torch
from PIL import Image
from torchvision.models import (efficientnet_b0, EfficientNet_B0_Weights,)

from core.logger import get_logger

logger = get_logger(__name__)


class EmbeddingService:
    """
    Generates image embeddings using a pretrained EfficientNet-B0 model.
    """

    def __init__(self):

        logger.info("Loading EfficientNet-B0 model...")

        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

        logger.info(f"Using device: {self.device}")

        self.weights = EfficientNet_B0_Weights.DEFAULT

        self.model = efficientnet_b0( weights=self.weights)

        # Remove the final classification layer
        self.model.classifier = torch.nn.Identity()

        self.model.to(self.device)

        self.model.eval()

        self.transform = self.weights.transforms()

        logger.info("Embedding model loaded successfully.")

    def generate_embedding(
        self, image_path: str | Path,) -> List[float]:

        image_path = Path(image_path)

        if not image_path.exists():
            raise FileNotFoundError(
                f"{image_path} does not exist."
            )

        logger.info(f"Generating embedding for {image_path.name}")

        image = Image.open(image_path)

        image = image.convert("RGB")

        image_tensor = self.transform(image)

        image_tensor = image_tensor.unsqueeze(0)

        image_tensor = image_tensor.to(self.device)

        with torch.no_grad():

            embedding = self.model(image_tensor)

        embedding = embedding.squeeze(0)

        embedding = embedding.cpu().numpy().tolist()

        logger.info(
            f"Generated embedding ({len(embedding)} dimensions)")

        return embedding

    def generate_embeddings(
        self,
        image_paths: List[str | Path],) -> List[List[float]]:

        embeddings = []

        for image_path in image_paths:

            try:

                embedding = self.generate_embedding(image_path)

                embeddings.append(embedding)

            except Exception as e:

                logger.error( f"Failed to process {image_path}: {e}")

        return embeddings