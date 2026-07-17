import ast

import matplotlib.pyplot as plt

from database.embedd_repository import EmbeddingRepository

from services.visualization_service import VisualizationService

from core.logger import get_logger


logger = get_logger(__name__)


def main():

    repository = EmbeddingRepository()

    visualization = VisualizationService()

    logger.info("Loading embeddings...")

    rows = repository.get_all_embeddings()

    embeddings = []

    species = []

    paths = []

    for row in rows:

        image_id = row[0]

        vector = row[1]

        species_name = row[2]

        local_path = row[3]

        if isinstance(vector, str):

            vector = ast.literal_eval(vector)

        embeddings.append(vector)

        species.append(species_name)

        paths.append(local_path)

    logger.info(f"Loaded {len(embeddings)} embeddings")

    points = visualization.reduce_dimension(embeddings)

    plt.figure(figsize=(14,10))

    plt.scatter(points[:150,0],points[:150,1], s=15, )

    for i in range(150):

        plt.annotate(species[i],(points[i,0],points[i,1]), fontsize=6,)

    plt.title("Animal Embeddings (PCA)")

    plt.xlabel("Principal Component 1")

    plt.ylabel("Principal Component 2")

    plt.grid(True)

    plt.show()

    repository.close()


if __name__ == "__main__":

    main()