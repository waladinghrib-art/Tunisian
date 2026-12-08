import json
from pathlib import Path

LANGUAGES = {"en": "English", "aeb": "Deerje Tounsíe"}
DEFAULT_LANGUAGE = "aeb" 

_FOLDER = Path(__file__).parent / "translations"
TEXTS = {
    code: json.loads((_FOLDER / f"{code}.json").read_text(encoding="utf-8"))
    for code in LANGUAGES
    if (_FOLDER / f"{code}.json").exists()
}

def translate(lang, key, **values):
    text = TEXTS.get(lang, {}).get(key)
    if text is None:
        text = TEXTS.get(DEFAULT_LANGUAGE, {}).get(key, key)
    return text.format(**values) if values else text