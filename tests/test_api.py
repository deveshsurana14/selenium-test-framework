"""API tests — REST / JSON validation via the reusable ApiClient.

Fast, browser-free checks of status codes, response structure, and content.
This mirrors the 'REST / JSON / API-based automation' requirement directly.
"""
import pytest

from utils.api_client import ApiClient


@pytest.fixture
def api():
    return ApiClient()


@pytest.mark.api
def test_get_post_returns_200(api):
    """
    Given the API is available
    When we GET a single post
    Then the status code is 200
    """
    response = api.get("/posts/1")
    assert response.status_code == 200


@pytest.mark.api
def test_post_response_schema(api):
    """
    Given we GET a single post
    Then the JSON body contains the expected fields
    """
    body = api.get("/posts/1").json()
    for field in ("userId", "id", "title", "body"):
        assert field in body, f"Missing field: {field}"
    assert body["id"] == 1


@pytest.mark.api
def test_get_all_posts_returns_list(api):
    """
    Given we GET the posts collection
    Then a non-empty list is returned
    """
    body = api.get("/posts").json()
    assert isinstance(body, list)
    assert len(body) > 0


@pytest.mark.api
def test_create_post(api):
    """
    Given a new post payload
    When we POST it
    Then the API echoes it back with a new id and 201 status
    """
    payload = {"title": "sdet", "body": "framework demo", "userId": 1}
    response = api.post("/posts", json=payload)
    assert response.status_code == 201
    body = response.json()
    assert body["title"] == "sdet"
    assert "id" in body
