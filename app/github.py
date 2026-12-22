import re

import requests


def latest_release(repo):
    if not re.fullmatch(r"[A-Za-z0-9-]+/[\w.-]+", repo):
        raise ValueError("Use the form owner/name.")
    url = f"https://api.github.com/repos/{repo}/releases/latest"
    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException:
        raise ValueError("Couldn't reach GitHub. Try again.")
    if response.status_code == 404:
        raise ValueError("No release found for that repository.")
    if not response.ok:
        raise ValueError("GitHub refused the request. Try again later.")
    data = response.json()
    return data["tag_name"], data["published_at"][:10]
