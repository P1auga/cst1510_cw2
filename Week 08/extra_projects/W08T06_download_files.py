import requests

image = requests.get("https://httpbin.org/image/png")
with open("downloaded.png", "wb") as f:
    f.write(image.content)

robots = requests.get("https://httpbin.org/robots.txt")
with open("robots.txt", "wb") as f:
    f.write(robots.content)

print("downloaded.png:", len(image.content), "bytes")
print("robots.txt:", len(robots.content), "bytes")
