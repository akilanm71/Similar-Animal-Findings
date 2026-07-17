from pathlib import Path

from database.img_repository import ImageRepository
from database.embedd_repository import EmbeddingRepository

from services.emb_service import EmbeddingService

from models.img_embed import ImageEmbedding

from core.logger import get_logger

logger = get_logger(__name__)


def main():

    image_repo = ImageRepository()

    embedding_repo = EmbeddingRepository()

    embedding_service = EmbeddingService()

    logger.info("Starting embedding generation...")

    images = image_repo.get_downloaded()   

    count = 0

    for image in images:

        image_id = image[0]

        local_path = image[1]       # local_path column

        if local_path is None:

            continue

        if not Path(local_path).exists():

            print(image)
            print(local_path)

            logger.warning(f"{local_path} not found.")

            continue

        if embedding_repo.exists(image_id):

            logger.info(f"Embedding already exists for {image_id}")

            continue

        embedding_vector = embedding_service.generate_embedding(
            local_path
        )

        embedding = ImageEmbedding(

            image_id=image_id,

            model_name="efficientnet_b0",

            embedding_vector=embedding_vector

        )

        embedding_repo.insert_embedding(
            embedding
        )

        count += 1

    logger.info(f"Generated {count} embeddings")

    image_repo.close()

    embedding_repo.close()

    logger.info("Finished")


if __name__ == "__main__":

    main()