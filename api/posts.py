from api.client import ApiClient


class PostsApi:
    """Endpoints under /posts."""

    def __init__(self, client: ApiClient):
        self.client = client

    def list_posts(self, **params):
        return self.client.get("/posts", params=params)

    def get_post(self, post_id):
        return self.client.get(f"/posts/{post_id}")

    def get_comments(self, post_id):
        return self.client.get(f"/posts/{post_id}/comments")

    def create_post(self, payload):
        return self.client.post("/posts", payload)

    def replace_post(self, post_id, payload):
        return self.client.put(f"/posts/{post_id}", payload)

    def update_post(self, post_id, payload):
        return self.client.patch(f"/posts/{post_id}", payload)

    def delete_post(self, post_id):
        return self.client.delete(f"/posts/{post_id}")
