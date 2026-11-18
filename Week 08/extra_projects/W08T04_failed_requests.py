import requests

for url in ["https://httpbin.org/status/404", "https://httpbin.org/status/500"]:
    try:
        response = requests.get(url)
        response.raise_for_status()
        print(url, "-> OK", response.status_code)
    except requests.exceptions.HTTPError as e:
        code = e.response.status_code
        print("Request to {} failed with status {}.".format(url, code))
