from core.logger import get_logger



logger = get_logger(__name__)

import asyncio

from services.extractor import HttpClient
from extractors.observation_extractor import ObservationExtractor
from database.repository import ObservationRepository


from core.config import settings

async def main():

    client = HttpClient()

    extractor = ObservationExtractor()

    repository = ObservationRepository()

    all_observations = []

    for page in range(1, settings.max_pages + 1):  # 25 pages × 200 = 5000 observations
           
           logger.info(f"Fetching page {page}")
           data = await client.get_json(
        settings.inaturalist_base_url + "/observations",
        params={
            "page": page,
            "per_page": settings.observations_per_page,
        },
    )

           for item in data["results"]:
               observation = extractor.extract(item)
               all_observations.append(observation)

    repository.insert_many(all_observations)

    repository.close()

    logger.info(f"Inserted page {page} ({len(all_observations)} observations)")


if __name__ == "__main__":

    asyncio.run(main())