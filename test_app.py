import pytest
import allure
from app import get_json


@allure.feature("JSON response")
@allure.story("Posts API")
@allure.title("Test get_json with posts API (single post)")
@allure.description(
    "Проверяет, что get_json возвращает корректный JSON для одного поста."
)
@allure.severity(allure.severity_level.CRITICAL)
@allure.tag("json", "api", "posts")
@pytest.mark.asyncio
async def test_get_json_single_post():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    result = await get_json(url)

    assert result is not None
    assert result["id"] == 1
    assert result["userId"] == 1
    assert "title" in result
    assert "body" in result


@allure.feature("JSON response")
@allure.story("Posts API")
@allure.title("Test get_json with posts API (list of posts)")
@allure.description(
    "Проверяет, что get_json возвращает список постов и их количество больше нуля."
)
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("json", "api", "posts", "list")
@pytest.mark.asyncio
async def test_get_json_list_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    result = await get_json(url)

    assert result is not None
    assert isinstance(result, list)
    assert len(result) > 0
    assert "id" in result[0]


@allure.feature("Error handling")
@allure.story("Invalid URL")
@allure.title("Test get_json with invalid URL returns None")
@allure.description(
    "Проверяет, что при запросе к несуществующему URL функция возвращает None."
)
@allure.severity(allure.severity_level.MINOR)
@allure.tag("json", "api", "error")
@pytest.mark.asyncio
async def test_get_json_invalid_url():
    url = "https://jsonplaceholder.typicode.com/nonexistent-page-404"
    result = await get_json(url)

    assert result is None