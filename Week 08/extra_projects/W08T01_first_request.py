import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
print("Status:", response.status_code)

post = response.json()
print("Title:", post["title"])
