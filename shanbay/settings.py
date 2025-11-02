import os
import pathlib

BASE_DIR = pathlib.Path(__file__).parent.parent

COOKIE_FILE = BASE_DIR / "cookie.txt"

if COOKIE_FILE.exists():
    with open(COOKIE_FILE, "r", encoding="utf-8") as f:
        COOKIE = f.read().strip()

else:
    COOKIE = os.environ.get("SHANBAY_COOKIE", "")

HEADERS = {
    "accept": "application/json, text/plain, */*",
    "accept-language": "zh-CN,zh;q=0.9,en;q=0.8",
    "origin": "https://web.shanbay.com",
    "priority": "u=1, i",
    "referer": "https://web.shanbay.com/",
    "sec-ch-ua": '"Google Chrome";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-site",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
    "x-csrftoken": "93b30a3b976f80b707f690393e8f11de",
    "cookie": COOKIE,
}

GET_WORDS_URL = "https://apiv3.shanbay.com/wordsapp/user_material_books/vdiwz/learning/words/unlearned_items"

JS_FILE = BASE_DIR / "js" / "bays4.js"

DATA_DIR = BASE_DIR / "data/data"

JSON_DIR = BASE_DIR / "data/json"

WORD_TABLES = (
    {
        "name": "四级词汇：词根+联想记忆法(乱序便携版)",
        "ipp": "10",
    },
)
