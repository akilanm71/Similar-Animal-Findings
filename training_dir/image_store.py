import asyncio
import aiohttp

from database.img_repository import ImageRepository
from services.img_downloader import ImageDownloader
from core.logger import get_logger

logger = get_logger(__name__)


async def main():

    repository = ImageRepository()

    downloader = ImageDownloader()

    rows = repository.get_not_downloaded()

    async with aiohttp.ClientSession() as session:

        for row in rows:

            image_id = row[0]
            observation_id = row[1]
            species_name = row[2]
            image_url = row[3]

            path = await downloader.download(
                session=session,
                species_name=species_name,
                observation_id=observation_id,
                image_id=image_id,
                image_url=image_url,
            )

            if path is not None:

                repository.mark_downloaded(
                    image_id=image_id,
                    local_path=str(path),
                    width=None,
                    height=None,
                )

    repository.close()

    logger.info("Finished downloading images")


if __name__ == "__main__":

    asyncio.run(main())