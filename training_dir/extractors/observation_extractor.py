from models.observation import Observation



class ObservationExtractor:

    def extract(self, data: dict) -> Observation:

        taxon = data.get("taxon") or {}
        geojson = data.get("geojson") or {}
        photos = data.get("photos") or []
        user = data.get("user") or {}
        coordinates = geojson.get("coordinates", [None, None])

        image_url = photos[0].get("url") if photos else None

        return Observation(
            observation_id=data["id"],
            species_name=data.get("species_guess"),
            scientific_name=taxon.get("name"),
            observed_on=data.get("observed_on"),
            latitude=coordinates[1],
            longitude=coordinates[0],
            place_name=data.get("place_guess"),

            quality_grade=data.get("quality_grade"),

            image_url=image_url,

            image_path=None,

            user_id=user.get("id"),

            taxon_id=taxon.get("id"),

            created_at=data.get("created_at"),

            updated_at=data.get("updated_at"),
)