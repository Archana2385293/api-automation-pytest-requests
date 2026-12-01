import pytest
from jsonschema import validate

from schemas.schemas import USER_SCHEMA


@pytest.mark.smoke
def test_list_users_returns_10_users(users_api):
    response = users_api.list_users()
    assert response.status_code == 200
    assert len(response.json()) == 10


@pytest.mark.schema
def test_every_user_matches_schema(users_api):
    for user in users_api.list_users().json():
        validate(instance=user, schema=USER_SCHEMA)


@pytest.mark.regression
def test_user_emails_are_unique(users_api):
    emails = [u["email"] for u in users_api.list_users().json()]
    assert len(emails) == len(set(emails))


@pytest.mark.regression
def test_get_user_by_id(users_api):
    response = users_api.get_user(1)
    assert response.status_code == 200
    assert response.json()["username"] == "Bret"


@pytest.mark.regression
def test_user_posts_belong_to_that_user(users_api):
    response = users_api.get_user_posts(2)
    posts = response.json()
    assert response.status_code == 200
    assert len(posts) == 10
    assert {p["userId"] for p in posts} == {2}


@pytest.mark.regression
def test_user_has_todos(users_api):
    response = users_api.get_user_todos(1)
    assert response.status_code == 200
    assert len(response.json()) == 20
