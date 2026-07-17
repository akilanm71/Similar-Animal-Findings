from typing import List

from database.connection import Database
from core.logger import get_logger

logger = get_logger(__name__)


class SimilarityService:

    def __init__(self):

        self.db = Database()

        logger.info("SimilarityService initialized")

    
    # Find Similar Images
    

    def find_similar_images(self,embedding: List[float],limit: int = 10,):

        cursor = self.db.cursor()

        query = """
        SELECT

            ie.image_id,

            i.local_path,

            o.species_name,

            o.scientific_name,

            ie.model_name,

            ie.embedding_vector <=> %s::vector
            AS cosine_distance

        FROM image_embeddings ie

        JOIN images i

            ON ie.image_id = i.image_id

        JOIN observations o

            ON i.observation_id = o.observation_id

        ORDER BY ie.embedding_vector <=> %s::vector

        LIMIT %s;
        """

        cursor.execute(
            query,
            (
                embedding,
                embedding,
                limit,
            ),
        )

        rows = cursor.fetchall()

        results = []

        for row in rows:

            results.append(

                {
                    "image_id": row[0],
                    "local_path": row[1],
                    "species_name": row[2],
                    "scientific_name": row[3],
                    "model_name": row[4],
                    "cosine_distance": float(row[5]),
                }

            )

        logger.info(f"Found {len(results)} similar images")

        return results

    
    # Find by Image ID
    

    def find_similar_by_image_id(self,image_id: int,limit: int = 10,):

        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT embedding_vector

            FROM image_embeddings

            WHERE image_id = %s;
            """,
            (image_id,),
        )

        row = cursor.fetchone()

        if row is None:

            raise ValueError(
                f"No embedding found for image {image_id}"
            )

        embedding = row[0]

        return self.find_similar_images(embedding,limit,)

    
    # Count
    
    def count(self):

        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM image_embeddings;
            """
        )

        return cursor.fetchone()[0]

   
    # Close

    def close(self):

        self.db.close()

        logger.info(
            "SimilarityService closed"
        )