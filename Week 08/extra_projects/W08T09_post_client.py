import requests


class PostClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def get_post(self, post_id):
        url = "{}/posts/{}".format(self.base_url, post_id)
        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.Timeout:
            print("Timed out fetching post", post_id)
        except requests.exceptions.HTTPError as e:
            print("HTTP error for post {}: {}".format(post_id, e.response.status_code))
        except requests.exceptions.RequestException as e:
            print("Request failed for post {}: {}".format(post_id, e))
        return None

    def get_user_posts(self, user_id):
        url = "{}/posts".format(self.base_url)
        try:
            response = requests.get(url, params={"userId": user_id}, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.Timeout:
            print("Timed out fetching posts for user", user_id)
        except requests.exceptions.HTTPError as e:
            print("HTTP error for user {}: {}".format(user_id, e.response.status_code))
        except requests.exceptions.RequestException as e:
            print("Request failed for user {}: {}".format(user_id, e))
        return None


client = PostClient("https://jsonplaceholder.typicode.com")

post = client.get_post(1)
if post:
    print("Post 1:", post["title"])

posts = client.get_user_posts(3)
if posts is not None:
    print("User 3 has", len(posts), "posts")
