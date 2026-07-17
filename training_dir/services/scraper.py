import asyncio
import aiohttp


class HttpClient:
    def __init__(self, headers=None, timeout=30, retries=3):
        
        self.headers = headers or {"User-Agent": "WildVisionAI/1.0"}

        self.timeout = aiohttp.ClientTimeout(total=timeout)

        self.retries = retries

    async def _request(self, method, url, **kwargs):
        """
        Generic HTTP request with retry support.
        """

        last_error = None

        for attempt in range(self.retries):

            try:
                async with aiohttp.ClientSession( headers=self.headers, timeout=self.timeout) as session:

                    async with session.request(method, url,**kwargs) as response:

                        self._check_status(response)

                        return response

            except (aiohttp.ClientError, asyncio.TimeoutError) as error:

                last_error = error

                if attempt < self.retries - 1:
                    
                    await asyncio.sleep(2)

        raise last_error

    async def get(self, url, params=None):
       
        return await self._request("GET", url, params=params)

    async def post(self, url, json=None):
        return await self._request( "POST", url, json=json)

    async def get_json(self, url, params=None):

        response = await self.get(url, params=params)

        return await response.json()

    async def get_html(self, url, params=None):

        response = await self.get( url, params=params)

        return await response.text()

    async def download_file(self, url, destination):

        response = await self.get(url)

        with open(destination, "wb") as file:

            async for chunk in response.content.iter_chunked(1024):

                file.write(chunk)

    def _check_status(self, response):

        if response.status >= 400:

            raise aiohttp.ClientResponseError(
                request_info=response.request_info,
                history=response.history,
                status=response.status,
                message=response.reason,
                headers=response.headers,)
        
