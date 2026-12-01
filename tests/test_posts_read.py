import pytest
from jsonschema import validate

from schemas.schemas import COMMENT_SCHEMA, POST_SCHEMA
from utils.config import MAX_RESPONSE_TIME


@pytest.mark.smoke
def test_list_posts_returns_100_items(posts_api):
    response = posts_api.list_posts()
    assert response.status_code == 200
    assert len(response.json()) == 100


@pytest.mark.smoke
def test_response_time_is_within_limit(posts_api):
    response = posts_api.list_posts()
    assert response.elapsed.total_seconds() < MAX_RESPONSE_TIME


@pytest.mark.regression
def test_content_type_is_json(posts_api):
    response = posts_api.get_post(1)
    assert "application/json" in response.headers["Content-Type"]


@pytest.mark.schema
def test_single_post_matches_schema(posts_api):
    response = posts_api.get_post(1)
    assert response.status_code == 200
    validate(instance=response.json(), schema=POST_SCHEMA)


@pytest.mark.schema
def test_every_post_in_list_matches_schema(posts_api):
    for post in posts_api.list_posts().json():
        validate(instance=post, schema=POST_SCHEMA)


@pytest.mark.regression
@pytest.mark.parametrize("post_id", [1, 25, 50, 100])
def test_get_post_by_id_returns_same_id(posts_api, post_id):
    response = posts_api.get_post(post_id)
    assert response.status_code == 200
    assert response.json()["id"] == post_id


@pytest.mark.regression
def test_filter_posts_by_user_id(posts_api):
    response = posts_api.list_posts(userId=3)
    posts = response.json()
    assert response.status_code == 200
    assert len(posts) == 10
    assert all(p["userId"] == 3 for p in posts)


@pytest.mark.regression
def test_comments_for_a_post_belong_to_that_post(posts_api):
    response = posts_api.get_comments(1)
    comments = response.json()
    assert response.status_code == 200
    assert len(comments) == 5
    for comment in comments:
        assert comment["postId"] == 1
        validate(instance=comment, schema=COMMENT_SCHEMA)
