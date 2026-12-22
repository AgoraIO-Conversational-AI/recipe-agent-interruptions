import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import interruption_config as ic  # noqa: E402


def test_interruptible_default():
    assert ic.build_interruption_config(None) == {"mode": "start_of_speech"}
    assert ic.build_interruption_config("interruptible") == {"mode": "start_of_speech"}


def test_uninterruptable():
    assert ic.build_interruption_config("uninterruptable") == {
        "mode": "off",
        "when_off": "append",
    }


def test_keywords():
    assert ic.build_interruption_config("keywords") == {
        "mode": "keywords",
        "keywords": ["stop", "wait", "hold on"],
    }


def test_keywords_list_is_not_shared():
    ic.build_interruption_config("keywords")["keywords"].append("x")
    assert ic.build_interruption_config("keywords")["keywords"] == ["stop", "wait", "hold on"]


def test_unknown_mode_defaults_to_interruptible():
    assert ic.build_interruption_config("bogus") == {"mode": "start_of_speech"}


def test_mode_is_case_insensitive():
    assert ic.build_interruption_config("KEYWORDS")["mode"] == "keywords"
    assert ic.build_interruption_config("Uninterruptable")["mode"] == "off"
