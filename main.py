import json

import requests

from config.config import paper_host_url, paper_app_key, paper_app_secret


def fn_au10001(host, app_key, app_secret):
    """접근토큰 발급 (examples/get-token.py 참조)"""
    url = host + "/oauth2/token"
    headers = {"Content-Type": "application/json;charset=UTF-8"}
    data = {
        "grant_type": "client_credentials",
        "appkey": app_key,
        "secretkey": app_secret,
    }

    response = requests.post(url, headers=headers, json=data, timeout=10)

    body = response.json()
    token = body.get("token")
    if response.status_code != 200 or not token:
        print("토큰 발급 실패:", response.status_code, json.dumps(body, ensure_ascii=False))
    return token


def fn_ka10032(host, token, data, cont_yn="N", next_key=""):
    """거래대금상위요청 (examples/top-trade-val.py 참조)"""
    url = host + "/api/dostk/rkinfo"
    headers = {
        "Content-Type": "application/json;charset=UTF-8",
        "authorization": f"Bearer {token}",
        "cont-yn": cont_yn,
        "next-key": next_key,
        "api-id": "ka10032",
    }

    response = requests.post(url, headers=headers, json=data, timeout=10)

    print("Code:", response.status_code)
    print(
        "Header:",
        json.dumps(
            {k: response.headers.get(k) for k in ["next-key", "cont-yn", "api-id"]},
            indent=4,
            ensure_ascii=False,
        ),
    )
    print("Body:", json.dumps(response.json(), indent=4, ensure_ascii=False))
    return response


if __name__ == "__main__":
    # 1. 모의투자 토큰 발급
    print("===== 모의투자 토큰 발급 =====")
    paper_token = fn_au10001(paper_host_url, paper_app_key, paper_app_secret)
    print("모의투자 토큰:", paper_token)

    if not paper_token:
        raise SystemExit("토큰을 발급받지 못해 거래대금 상위 조회를 중단합니다.")

    # 2. 모의투자 서버에서 거래대금 상위 종목 조회
    print("\n===== 거래대금 상위 종목 조회 (모의투자) =====")
    params = {
        "mrkt_tp": "001",  # 시장구분 000:전체, 001:코스피, 101:코스닥
        "mang_stk_incls": "1",  # 관리종목포함 0:미포함, 1:포함
        "stex_tp": "3",  # 거래소구분 1:KRX, 2:NXT, 3:통합
    }
    fn_ka10032(paper_host_url, paper_token, params)
