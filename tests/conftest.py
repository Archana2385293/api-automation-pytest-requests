import pytest

from api.client import ApiClient
from api.posts import PostsApi
from api.users import UsersApi


@pytest.fixture(scope="session")
def client():
    c = ApiClient()
    yield c
    c.close()


@pytest.fixture(scope="session")
def posts_api(client):
    return PostsApi(client)


@pytest.fixture(scope="session")
def users_api(client):
    return UsersApi(client)


@pytest.fixture
def new_post_payload():
    return {"title": "API automation practice", "body": "created from a pytest test", "userId": 1}
