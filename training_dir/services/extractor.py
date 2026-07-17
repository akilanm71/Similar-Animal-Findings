import aiohttp
import asyncio
import pandas as pd

class HttpClient:

    async def get_json(self, url, params=None):

        async with aiohttp.ClientSession() as session:

            async with session.get(url, params=params) as response:

                response.raise_for_status()

                return await response.json()
            
    async def download_image(self, url, path):

       async with aiohttp.ClientSession() as session:

          async with session.get(url) as response:

               response.raise_for_status()

               with open(path, "wb") as f:

                    f.write(await response.read())

    async def get_html(self, url):

        async with aiohttp.ClientSession() as session:

          async with session.get(url) as response:

              response.raise_for_status()

              return await response.text()


ds = HttpClient()

async def main():

     sd =  await ds.get_json("https://api.inaturalist.org/v1/observations")
     
     print(type(sd))
     print(sd.keys())

     print(type(sd["results"]))
     print(len(sd["results"]))

     print(type(sd["results"][0]))
     print(sd["results"][0].keys(), sep = "\n")
     dx = pd.DataFrame(sd["results"])

     print(dx.head())

if __name__ == "__main__":

     asyncio.run(main())
      