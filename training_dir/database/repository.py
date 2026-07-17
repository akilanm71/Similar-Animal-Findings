from typing import Optional


from models.observation import Observation

from database.connection import Database



class ObservationRepository:

    def __init__(self):

        self.db = Database()

    def insert(self, observation: Observation):

        cursor = self.db.cursor()

        cursor.execute(
            """
            INSERT INTO observations (
    observation_id,
    species_name,
    scientific_name,
    observed_on,
    latitude,
    longitude,
    place_name,
    quality_grade,
    image_url,
    image_path,
    user_id,
    taxon_id,
    created_at,
    updated_at)

            VALUES
            (
                %s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s
            )
            ON CONFLICT (observation_id)
            DO NOTHING
            """,
            (
               
    observation.observation_id,
    observation.species_name,
    observation.scientific_name,
    observation.observed_on,
    observation.latitude,
    observation.longitude,
    observation.place_name,
    observation.quality_grade,
    observation.image_url,
    observation.image_path,
    observation.user_id,
    observation.taxon_id,
    observation.created_at,
    observation.updated_at,

            )
        )

        self.db.commit()

        cursor.close()

    def insert_many(self, observations: list[Observation]):

        cursor = self.db.cursor()

        values = []

        for obs in observations:

            values.append(
    (
        obs.observation_id,
        obs.species_name,
        obs.scientific_name,
        obs.observed_on,
        obs.latitude,
        obs.longitude,
        obs.place_name,
        obs.quality_grade,
        obs.image_url,
        obs.image_path,
        obs.user_id,
        obs.taxon_id,
        obs.created_at,
        obs.updated_at,
    )
)

        cursor.executemany(
             """
            INSERT INTO observations
           (
    observation_id,
    species_name,
    scientific_name,
    observed_on,
    latitude,
    longitude,
    place_name,
    quality_grade,
    image_url,
    image_path,
    user_id,
    taxon_id,
    created_at,
    updated_at)

            VALUES
            (
                %s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s
            )
            ON CONFLICT (observation_id)
            DO NOTHING
            """,
            values,
        )

        self.db.commit()

        cursor.close()

    def get(self, observation_id: int) -> Optional[tuple]:

        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT *
            FROM observations
            WHERE observation_id=%s
            """,
            (observation_id,),
        )

        result = cursor.fetchone()

        cursor.close()

        return result

    def get_all(self) -> list[tuple]:

        cursor = self.db.cursor()

        cursor.execute(
            """
            SELECT *
            FROM observations
            """
        )

        result = cursor.fetchall()

        cursor.close()

        return result

    def delete(self, observation_id: int):

        cursor = self.db.cursor()

        cursor.execute(
            """
            DELETE
            FROM observations
            WHERE observation_id=%s
            """,
            (observation_id,),
        )

        self.db.commit()

        cursor.close()

    def close(self):

        self.db.close()