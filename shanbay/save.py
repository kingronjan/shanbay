import json

from shanbay.parser import parse_all
from shanbay import settings


def save():
    with open(settings.BASE_DIR / "data/all_words.json", "w", encoding="utf-8") as f:
        f.write('[\n')
        for data in parse_all():
            json.dump(data, f, indent=4, ensure_ascii=False)
            f.write(',\n')
        f.seek(f.tell() - 2)  # Remove the last comma and newline
        f.write(']\n')


if __name__ == "__main__":
    save()
