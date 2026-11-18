import requests


def get_with_retry(url, attempts=3):
    for attempt in range(1, attempts + 1):
        try:
            return requests.get(url, timeout=2)
        except requests.exceptions.Timeout:
            print("Attempt {}/{} timed out.".format(attempt, attempts))
    print("Giving up on {} after {} attempts.".format(url, attempts))
    return None


try:
    requests.get("https://httpbin.org/delay/5", timeout=2)
except requests.exceptions.Timeout:
    print("Request to https://httpbin.org/delay/5 timed out.")

response = get_with_retry("https://httpbin.org/delay/5")
print("Result:", response)
