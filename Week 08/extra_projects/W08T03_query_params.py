import requests

response = requests.get(
    "https://jsonplaceholder.typicode.com/posts", params={"userId": 1}
)
posts = response.json()

print("Status:", response.status_code)
print("Posts for user 1:", len(posts))
for post in posts:
    print("-", post["title"])
