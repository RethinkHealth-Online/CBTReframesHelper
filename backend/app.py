from flask import Flask, request, jsonify, send_from_directory
from pathlib import Path
import sys
# ensure project root is on sys.path so package imports work when running this file directly
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backend.cbt.heuristics import detect_styles, generate_reframes

app = Flask(__name__, static_folder=str(Path(__file__).resolve().parents[1] / 'frontend'), static_url_path='')


@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json() or {}
    text = data.get('text', '').strip()
    if not text:
        return jsonify({"error": "no text provided"}), 400
    
    # Try LLM-based style detection first, fall back to rule-based
    styles = None
    styles_detected_by_llm = False
    styles_llm_raw = None
    try:
        from backend.llm import detect_styles_with_llm
        llm_styles, llm_raw = detect_styles_with_llm(text)
        if llm_styles:
            styles = llm_styles
            styles_detected_by_llm = True
            styles_llm_raw = llm_raw
    except Exception:
        pass
    
    # Fall back to rule-based heuristics if LLM detection failed
    if not styles:
        from backend.cbt.heuristics import detect_styles
        styles = detect_styles(text)
    
    # Generate rule-based reframes first
    reframes = generate_reframes(styles, text, n=3)
    llm_reframes_used = False
    llm_raw = None
    
    # Optionally call an LLM for more compassionate reframes if available
    try:
        from backend.llm import generate_compassionate_reframes
        llm_result, reframes_llm_raw = generate_compassionate_reframes(text, styles, n=3)
        if llm_result and llm_result.get('reframes'):
            # prefer LLM reframes but keep detected styles
            llm_reframes_used = True
            return jsonify({
                "styles": styles, 
                "reframes": llm_result.get('reframes'), 
                "support": llm_result.get('support',''), 
                "llm_used": True,
                "llm_used_for_styles": styles_detected_by_llm,
                "llm_used_for_reframes": llm_reframes_used,
                "llm_raw_styles": styles_llm_raw,
                "llm_raw_reframes": reframes_llm_raw
            })
    except Exception:
        pass
    
    return jsonify({
        "styles": styles, 
        "reframes": reframes, 
        "llm_used": False,
        "llm_used_for_styles": styles_detected_by_llm,
        "llm_used_for_reframes": False,
        "llm_raw_styles": styles_llm_raw
    })


if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
