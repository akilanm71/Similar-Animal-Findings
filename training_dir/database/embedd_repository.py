from typing import List, Optional

from database.connection import Database
from models.img_embed import ImageEmbedding
from core.logger import get_logger

logger = get_logger(__name__)


class EmbeddingRepository:

    def __init__(self):

        self.db = Database()

        logger.info("EmbeddingRepository initialized")


    # INSERT
   
    def insert_embedding(self, embedding: ImageEmbedding,) -> int:

        cursor = self.db.cursor()

        query = """
        INSERT INTO image_embeddings
        (
            image_id,
            model_name,
            embedding_vector
        )
        VALUES
        (
            %s,
            %s,
            %s
        )
        RETURNING embedding_id;
        """

        cursor.execute(
            query,
            (
                embedding.image_id,
                embedding.model_name,
                embedding.embedding_vector,
            ),
        )

        embedding_id = cursor.fetchone()[0]

        self.db.commit()

        logger.info(f"Inserted embedding {embedding_id}")

        return embedding_id

    
    # BULK INSERT

    def insert_many(self,embeddings: List[ImageEmbedding],):

        cursor = self.db.cursor()

        query = """
        INSERT INTO image_embeddings
        (
            image_id,
            model_name,
            embedding_vector
        )
        VALUES
        (
            %s,
            %s,
            %s
        );
        """

        values = [

            (
                embedding.image_id,
                embedding.model_name,
                embedding.embedding_vector,) for embedding in embeddings]

        for value in values:

            cursor.execute(query, value)

        self.db.commit()

        logger.info(
            f"Inserted {len(embeddings)} embeddings"
        )

    
    # GET BY IMAGE

    def get_by_image(self,image_id: int,) -> Optional[tuple]:

        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT *
            FROM image_embeddings
            WHERE image_id = %s;
            """,
            (image_id,),)

        return cursor.fetchone()


    # GET ALL
        
    def get_all(self):

        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT *
            FROM image_embeddings;
            """)

        return cursor.fetchall()

    
    # UPDATE

    def update_embedding(self,image_id: int,
                         embedding_vector: list[float],model_name: str,):

        cursor = self.db.cursor()

        query = """
        UPDATE image_embeddings
        SET
            embedding_vector = %s,
            model_name = %s
        WHERE image_id = %s;
        """

        cursor.execute(
            query,
            (
                embedding_vector,
                model_name,
                image_id,
            ),
        )

        self.db.commit()

        logger.info(f"Updated embedding for image {image_id}")

    
    # DELETE
    
    def delete(self,image_id: int,):

        cursor = self.db.cursor()

        cursor.execute(
            """
            DELETE
            FROM image_embeddings
            WHERE image_id = %s;
            """,
            (image_id,),)

        self.db.commit()

        logger.info(f"Deleted embedding for image {image_id}")

    
    # EXISTS
    def exists(self,image_id: int,) -> bool:

        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT EXISTS
            (
                SELECT 1
                FROM image_embeddings
                WHERE image_id = %s
            );
            """,
            (image_id,),)

        return cursor.fetchone()[0]

    # COUNT

    def count(self):

        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM image_embeddings;
            """
        )

        return cursor.fetchone()[0]

    # CLOSE
   
    def close(self):

        self.db.close()

        logger.info("EmbeddingRepository closed")

    def get_all_embeddings(self):

        cursor = self.db.cursor()

        cursor.execute(
        """
        SELECT
            ie.image_id,
            ie.embedding_vector,
            i.species_name,
            i.local_path
        FROM image_embeddings ie
        JOIN images i
        ON ie.image_id = i.image_id;
        """
    )

        return cursor.fetchall()