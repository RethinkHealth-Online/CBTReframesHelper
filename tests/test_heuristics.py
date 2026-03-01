import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from backend.cbt.heuristics import detect_styles, generate_reframes


def test_detect_overgeneralizing():
    text = "I always mess up presentations."
    styles = detect_styles(text)
    assert any(s['style'] == 'overgeneralizing' or s['style'] == 'all_or_nothing' for s in styles)


def test_generate_reframes():
    text = "I always mess up presentations."
    styles = detect_styles(text)
    reframes = generate_reframes(styles, text, n=2)
    assert len(reframes) >= 1
