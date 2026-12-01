import pytest


@pytest.mark.smoke
def test_create_post_returns_201_and_echoes_data(posts_api, new_post_payload):
    response = posts_api.create_post(new_post_payload)
    body = response.json()
    assert response.status_code == 201
    assert body["title"] == new_post_payload["title"]
    assert body["body"] == new_post_payload["body"]
    assert body["userId"] == new_post_payload["userId"]
    assert "id" in body


@pytest.mark.regression
def test_put_replaces_the_whole_post(posts_api):
    payload = {"id": 1, "title": "replaced title", "body": "replaced body", "userId": 1}
    response = posts_api.replace_post(1, payload)
    assert response.status_code == 200
    assert response.json() == payload


@pytest.mark.regression
def test_patch_changes_only_the_given_field(posts_api):
    response = posts_api.update_post(1, {"title": "patched title"})
    body = response.json()
    assert response.status_code == 200
    assert body["title"] == "patched title"
    assert body["id"] == 1
    assert body["userId"] == 1


@pytest.mark.regression
def test_delete_post_returns_200(posts_api):
    response = posts_api.delete_post(1)
    assert response.status_code == 200


@pytest.mark.regression
def test_created_post_data_can_be_built_from_fixture(posts_api, new_post_payload):
    new_post_payload["title"] = "second title"
    response = posts_api.create_post(new_post_payload)
    assert response.json()["title"] == "second title"
