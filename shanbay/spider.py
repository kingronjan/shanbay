import os
import time

import requests

from shanbay import settings


def download():
    total_number = 3204
    ipp = "10"
    total_pages = (total_number // 10) + 2

    for number in range(1, total_pages):
        download_page(ipp, number)
        time.sleep(1)


def download_page(ipp, number):
    print(f"Downloading page {number}...")

    params = {
        "ipp": ipp,
        "page": number,
    }

    response = requests.get(
        settings.GET_WORDS_URL,
        params=params,
        headers=settings.HEADERS,
    )

    datafile = settings.DATA_DIR / ipp / f"{number}.dat"
    jsonfile = settings.JSON_DIR / ipp / f"{number}.json"

    datafile.parent.mkdir(parents=True, exist_ok=True)
    jsonfile.parent.mkdir(parents=True, exist_ok=True)

    with open(datafile, "w", encoding="utf-8") as f:
        f.write(response.json()["data"])

    cmd = f"node {settings.JS_FILE} --input {datafile} --output {jsonfile}"
    assert os.system(cmd) == 0

    print(f"Page {number} downloaded to {jsonfile}.")


if __name__ == "__main__":
    # download()
    download_page("10", 321)
