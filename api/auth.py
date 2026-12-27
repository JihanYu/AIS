import requests


def fn_au10001(host_url: str, app_key: str, app_secret: str) -> dict:
    """접근토큰 발급 (AU10001) — success, token, expires_dt, return_code, return_msg 반환"""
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
        expires_dt = body.get("expires_dt")
        return_code = body.get("return_code")
        return_msg = body.get("return_msg", "")

        if response.status_code == 200 and token and return_code in (0, None):
            return {
                "success": True,
                "token": token,
                "expires_dt": expires_dt,
                "return_code": return_code,
                "return_msg": return_msg,
            }
        return {
            "success": False,
            "token": None,
            "expires_dt": None,
            "return_code": return_code,
            "return_msg": return_msg,
        }
    except requests.exceptions.RequestException as e:
        return {
            "success": False,
            "token": None,
            "expires_dt": None,
            "return_code": None,
            "return_msg": str(e),
        }
