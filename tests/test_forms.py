import json, os, unicodedata
import pytest
from helpers.stress import stress
from tests.cases import CASES
from tests.forms import build

with open(os.path.join(os.path.dirname(__file__), "snapshot.json"), encoding="utf-8") as fh:
    SNAPSHOT = json.load(fh)


@pytest.mark.parametrize("verb,weak", CASES, ids=[f"{v}|{w}" for v, w in CASES])
def test_verb_forms_match_snapshot(verb, weak):
    assert build(verb, weak) == SNAPSHOT[f"{verb}|{weak}"]


def nfc(text):
    # "á" can be one character or "a" + accent mark; treat them as equal
    return unicodedata.normalize("NFC", text)


# Hand-written rules: these are statements you made, not just "whatever the code printed".
def test_passive_stress_falls_on_ultimate():
    assert nfc(stress("netjmaĝ", True)) == nfc("netjmáĝ")


def test_active_stress_falls_on_penultimate():
    assert nfc(stress("netjmaĝ", False)) == nfc("nétjmaĝ")


def test_onsetless_and_onset_syllables_weigh_the_same():
    # (C)VC-CVC: both syllables are equally heavy, so the penultimate is stressed
    assert nfc(stress("ekteb", False)) == nfc("ékteb")
    assert nfc(stress("aĝmal", False)) == nfc("áĝmal")
