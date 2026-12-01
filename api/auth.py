import requests


def fn_au10001(host_url: str, app_key: str, app_secret: str) -> str | None:
    """접근토큰 발급 (AU10001)"""
    url = host_url + "/oauth2/token"
    headers = {"Content-Type": "application/json;charset=UTF-8"}
    data = {
        "grant_type": "client_credentials",
        "appkey": app_key,
        "secretkey": app_secret,
    }
    try:
        response = requests.post(url, headers=headers, json=data, timeout=10)
        body = response.json()
        token = body.get("token")
        if response.status_code == 200 and token:
            return token
        return None
    except requests.exceptions.RequestException:
        return None
