import statistics

import pytest

from utils.config import MAX_RESPONSE_TIME


@pytest.mark.regression
def test_limit_returns_exact_number_of_posts(posts_api):
    response = posts_api.list_posts(_limit=5)
    assert response.status_code == 200
    assert len(response.json()) == 5


@pytest.mark.regression
def test_pagination_page_two_returns_posts_11_to_20(posts_api):
    response = posts_api.list_posts(_page=2, _limit=10)
    ids = [p["id"] for p in response.json()]
    assert ids == list(range(11, 21))


@pytest.mark.regression
def test_sort_by_title_descending(posts_api):
    response = posts_api.list_posts(_sort="title", _order="desc")
    titles = [p["title"] for p in response.json()]
    assert titles == sorted(titles, reverse=True)


@pytest.mark.regression
def test_completed_todos_filter(client):
    response = client.get("/todos", params={"completed": "true"})
    todos = response.json()
    assert response.status_code == 200
    assert todos
    assert all(t["completed"] is True for t in todos)


@pytest.mark.regression
def test_album_has_fifty_photos(client):
    response = client.get("/albums/1/photos")
    assert response.status_code == 200
    assert len(response.json()) == 50


@pytest.mark.regression
def test_nested_comments_route_matches_query_filter(posts_api, client):
    nested = posts_api.get_comments(1).json()
    filtered = client.get("/comments", params={"postId": 1}).json()
    assert nested == filtered


@pytest.mark.regression
def test_posts_response_headers(posts_api):
    response = posts_api.list_posts()
    assert "application/json" in response.headers["Content-Type"]
    assert "Cache-Control" in response.headers


@pytest.mark.smoke
def test_average_response_time_over_five_calls(posts_api):
    times = [posts_api.get_post(1).elapsed.total_seconds() for _ in range(5)]
    assert statistics.mean(times) < MAX_RESPONSE_TIME
    assert max(times) < MAX_RESPONSE_TIME * 2
