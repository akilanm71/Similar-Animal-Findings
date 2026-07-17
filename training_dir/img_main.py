import asyncio

from core.logger import get_logger
from core.config import settings

from services.extractor import HttpClient
from extractors.img_extractor import ImageExtractor
from database.img_repository import ImageRepository

logger = get_logger(__name__)


async def main():

    client = HttpClient()
    extractor = ImageExtractor()
    repository = ImageRepository()

    all_images = []

    for page in range(1, settings.max_pages + 1):

        logger.info(f"Fetching page {page}")

        data = await client.get_json(
            settings.inaturalist_base_url + "/observations",
            params={
                "page": page,
                "per_page": settings.observations_per_page,
            },
        )

        for observation in data["results"]:

            images = extractor.extract(observation)

            all_images.extend(images)

    repository.insert_many(all_images)

    repository.close()

    logger.info(f"Inserted {len(all_images)} images")


if __name__ == "__main__":
    asyncio.run(main())