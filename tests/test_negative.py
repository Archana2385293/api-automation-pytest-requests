import pytest


@pytest.mark.negative
@pytest.mark.parametrize("post_id", [0, 101, 9999, 123456])
def test_post_that_does_not_exist_returns_404(posts_api, post_id):
    response = posts_api.get_post(post_id)
    assert response.status_code == 404


@pytest.mark.negative
def test_unknown_user_returns_404(users_api):
    assert users_api.get_user(9999).status_code == 404


@pytest.mark.negative
def test_unknown_endpoint_returns_404(client):
    assert client.get("/this-endpoint-does-not-exist").status_code == 404


@pytest.mark.negative
def test_filter_with_no_matching_user_returns_empty_list(posts_api):
    response = posts_api.list_posts(userId=9999)
    assert response.status_code == 200
    assert response.json() == []
