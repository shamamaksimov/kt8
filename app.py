import aiohttp


async def get_json(url: str):
    """Асинхронно запрашивает URL и возвращает JSON-ответ или None при ошибке."""
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            if response.status == 200:
                data = await response.json()
                return data
            return None