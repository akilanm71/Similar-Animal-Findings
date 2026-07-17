from models.img_obs import Image


class ImageExtractor:

    def extract(self, data: dict) -> list[Image]:

        observation_id = data["id"]

        photos = data.get("photos", [])

        taxon = data.get("taxon") or {}

        species_name = (data.get("species_guess")
                       or taxon.get("preferred_common_name")
                       or taxon.get("name"))

        scientific_name = taxon.get("name")

        print("Species:", species_name)
        print("Scientific:", scientific_name)


        images = []

        for photo in photos:

            images.append(

                Image(

                    observation_id=observation_id,

                    species_name=species_name,

                    scientific_name=scientific_name,


                    image_url=photo.get("url"),

                    local_path=None,

                    width=photo.get("original_dimensions", {}).get("width"),

                    height=photo.get("original_dimensions", {}).get("height"),

                    downloaded=False,

                    created_at=data.get("created_at")

                )

            )

        return images