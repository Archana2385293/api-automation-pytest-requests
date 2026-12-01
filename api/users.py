from api.client import ApiClient


class UsersApi:
    """Endpoints under /users."""

    def __init__(self, client: ApiClient):
        self.client = client

    def list_users(self):
        return self.client.get("/users")

    def get_user(self, user_id):
        return self.client.get(f"/users/{user_id}")

    def get_user_posts(self, user_id):
        return self.client.get(f"/users/{user_id}/posts")

    def get_user_todos(self, user_id):
        return self.client.get(f"/users/{user_id}/todos")
