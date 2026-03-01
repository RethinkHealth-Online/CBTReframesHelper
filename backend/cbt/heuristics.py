import json
import re
from pathlib import Path
from typing import List, Dict, Any

BASE = Path(__file__).resolve().parents[2]
DATA_PATH = BASE / 'data' / 'thinking_styles.json'


def load_data() -> List[Dict[str, Any]]:
    if not DATA_PATH.exists():
        alt = Path(__file__).resolve().parents[3] / 'data' / 'thinking_styles.json'
        if alt.exists():
            with open(alt, 'r', encoding='utf-8') as f:
                return json.load(f)
    with open(DATA_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)


_STYLES = None


def _ensure_loaded():
    global _STYLES
    if _STYLES is None:
        _STYLES = load_data()


def detect_styles(text: str) -> List[Dict[str, Any]]:
    """Return a list of detected thinking styles with score and evidence."""
    _ensure_loaded()
    t = text.lower()
    results = []
    for s in _STYLES:
        score = 0
        evidence = []
        for kw in s.get('keywords', []):
            if kw in t:
                score += 1
                evidence.append(kw)
        for pattern in s.get('patterns', []):
            try:
                if re.search(pattern, t):
                    score += 2
                    evidence.append(pattern)
            except re.error:
                pass
        if score > 0:
            results.append({
                'style': s['id'],
                'label': s.get('label', s['id']),
                'score': score,
                'evidence': evidence,
                'description': s.get('description', '')
            })
    results.sort(key=lambda r: r['score'], reverse=True)
    return results


def generate_reframes(detected: List[Dict[str, Any]], text: str, n: int = 3) -> List[str]:
    _ensure_loaded()
    reframes = []
    used = set()
    for d in detected:
        if len(reframes) >= n:
            break
        style_id = d['style']
        style = next((s for s in _STYLES if s['id'] == style_id), None)
        if not style:
            continue
        for template in style.get('reframes', []):
            if len(reframes) >= n:
                break
            txt = template.replace('{thought}', text)
            if txt not in used:
                reframes.append(txt)
                used.add(txt)
    if not reframes:
        reframes = [
            f"What is an alternative, more balanced view of: '{text}'?",
            "What evidence supports and opposes this thought?",
        ]
    return reframes[:n]
