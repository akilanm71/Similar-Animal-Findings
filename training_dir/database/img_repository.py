from typing import List



from core.logger import get_logger
from database.connection import Database
from models.img_obs import Image

logger = get_logger(__name__)


class ImageRepository:

    def __init__(self):

        self.db = Database()

    def insert_image(self, image: Image) -> int:

        cursor = self.db.cursor()

        query = """
        INSERT INTO images
        (
            observation_id,
            species_name,
            scientific_name,
            image_url,
            local_path,
            width,
            height,
            downloaded
        )
        VALUES
        (
            %s,
            %s,
            %s,
            %s,
            %s,
            %s,
            %s,
            %s
        )
        RETURNING image_id;
        """

        cursor.execute(
            query,
            (
                image.observation_id,
                image.species_name,
                image.scientific_name,
                image.image_url,
                image.local_path,
                image.width,
                image.height,
                image.downloaded,
            ),
        )

        image_id = cursor.fetchone()[0]

        self.db.commit()

        logger.info(f"Inserted image {image_id}")

        return image_id

    def insert_many(self, images: List[Image]):

        cursor = self.db.cursor()

        query = """
        INSERT INTO images
        (
            observation_id,
            species_name,
            scientific_name,
            image_url,
            local_path,
            width,
            height,
            downloaded
        )
        VALUES
        (
            %s,
            %s,
            %s,
            %s,
            %s,
            %s,
            %s,
            %s
        );
        """

        values = [
            (
                image.observation_id,
                image.species_name,
                image.scientific_name,
                image.image_url,
                image.local_path,
                image.width,
                image.height,
                image.downloaded,
            )
            for image in images
        ]

        cursor = self.db.cursor()

        for value in values:
                print("VALUE =", value)
                cursor.execute(query, value)


        self.db.commit()

        logger.info(f"Inserted {len(images)} images")

    def get_downloaded(self):

        cursor = self.db.cursor()

        query = """
        SELECT
        image_id,
        local_path
        FROM images
        WHERE downloaded = TRUE;
        """

        cursor.execute(query)

        return cursor.fetchall()

    def get_by_observation(self, observation_id: int):

        cursor = self.db.cursor()

        query = """
        SELECT *
        FROM images
        WHERE observation_id = %s;
        """

        cursor.execute(query, (observation_id,))

        return cursor.fetchall()

    def get_not_downloaded(self):

        cursor = self.db.cursor()

        query = """
        SELECT 
        image_id,
        observation_id,
        species_name,
        image_url
        FROM images
        WHERE downloaded = TRUE;
        """

        cursor.execute(query)

        return cursor.fetchall()

    def mark_downloaded(
        self,
        image_id: int,
        local_path: str,
        width: int,
        height: int,
    ):

        cursor = self.db.cursor()

        query = """
        UPDATE images
        SET
            downloaded = TRUE,
            local_path = %s,
            width = %s,
            height = %s
        WHERE image_id = %s;
        """

        cursor.execute(
            query,
            (
                local_path,
                width,
                height,
                image_id,
            ),
        )

        self.db.commit()

        logger.info(f"Updated image {image_id}")

    def delete(self, image_id: int):

        cursor = self.db.cursor()

        cursor.execute(
            """
            DELETE FROM images
            WHERE image_id = %s;
            """,
            (image_id,),
        )

        self.db.commit()

        logger.info(f"Deleted image {image_id}")

    def close(self):

        self.db.close()

        logger.info("ImageRepository closed")