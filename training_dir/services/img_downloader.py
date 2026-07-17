import aiohttp
from pathlib import Path

from core.logger import get_logger

logger = get_logger(__name__)


class ImageDownloader:

    def __init__(self, image_folder="Image_store"):

        self.image_folder = Path(image_folder)

        self.image_folder.mkdir(parents=True, exist_ok=True)

    async def download(
        self,
        session: aiohttp.ClientSession,
        species_name: str,
        observation_id: int,
        image_id: int,
        image_url: str,):

        try:

            async with session.get(image_url) as response:

                if response.status != 200:

                    logger.error(
                        f"Failed downloading image {image_id}"
                    )

                    return None

                content = await response.read()

                if species_name is None:
                      species = "Unknown"
                else:
                      species = species_name.replace(" ", "_")

                for ch in ['/', '\\', ':', '*', '?', '"', '<', '>', '|']:
                    species = species.replace(ch, "_")

                extension = Path(image_url).suffix

                if extension.lower() not in [".jpg", ".jpeg", ".png", ".webp"]:
                    extension = ".jpg"

                filename = (
                    f"{species}_{observation_id}_{image_id}{extension}"
                )

                file_path = self.image_folder / filename

                with open(file_path, "wb") as f:

                    f.write(content)

                logger.info(
                    f"Downloaded {filename}"
                )

                return file_path

        except Exception as e:

            logger.exception(
                f"Error downloading image {image_id}: {e}"
            )

            return None

    """         file_path = self.image_folder / f"{image_id}.jpg"

                with open(file_path, "wb") as f:

                    f.write(content)

                logger.info(f"Downloaded {image_id}")

                return file_path

        except Exception as e:

            logger.exception(e)

            return None  """