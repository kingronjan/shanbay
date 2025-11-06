import json
import os

from shanbay import settings


def parse(jsonfile):
    results = json.load(open(jsonfile, "r", encoding="utf-8"))
    objects = results["objects"]

    for obj in objects:
        word = obj["vocab_with_senses"]["word"]
        yield {
            "word": word,
            "sound": obj["vocab_with_senses"]["sound"],
            "cn": [
                {"pos": sense["pos"], "definition": sense["definition_cn"]}
                for sense in obj["vocab_with_senses"]["senses"]
            ],
        }


def parse_all():
    for dirpath, _, filenames in os.walk(settings.JSON_DIR):
        for filename in filenames:
            jsonfile = os.path.join(dirpath, filename)
            yield from parse(jsonfile)
