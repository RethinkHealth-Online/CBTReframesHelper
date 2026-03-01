import os
import json
from typing import List, Dict, Any


def _build_prompt(text: str, styles: List[Dict[str, Any]], n: int = 3) -> str:
    styles_summary = "\n".join([f"- {s['label']}: {s.get('description','')} (evidence: {', '.join(s.get('evidence', []))})" for s in styles])
    prompt = f"""
You are a compassionate, evidence-based cognitive therapist assistant. The user provided an unhelpful thought and a list of detected thinking styles. Produce {n} concise, empathetic, and practical reframes that are suitable for a client to repeat to themselves. Keep each reframe one or two short sentences. Also include a single short validating/supportive sentence.

User thought:
"{text}"

Detected styles:
{styles_summary}

Return a JSON object with keys: "reframes" (array of strings) and "support" (single string). Do NOT include any additional keys or commentary.
"""
    return prompt


def generate_compassionate_reframes(text: str, styles: List[Dict[str, Any]], n: int = 3) -> tuple:
    """Generate compassionate reframes using OpenAI if API key is available.

    Returns a tuple: ({"reframes": [...], "support": "..."}, raw_response)
    If no API key is present, returns (None, None).
    """
    openai_key = os.environ.get('OPENAI_API_KEY')
    if not openai_key:
        return None, None
    try:
        import openai
        openai.api_key = openai_key
        prompt = _build_prompt(text, styles, n)
        model = os.environ.get('OPENAI_MODEL', 'gpt-3.5-turbo')
        resp = openai.ChatCompletion.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300,
            temperature=0.8,
        )
        content = resp['choices'][0]['message']['content']
        raw_response = {
            "prompt": prompt,
            "model": model,
            "api_response": {
                "choices": resp.get('choices', []),
                "usage": resp.get('usage', {}),
                "model": resp.get('model'),
                "id": resp.get('id'),
                "created": resp.get('created'),
                "finish_reason": resp['choices'][0].get('finish_reason') if resp.get('choices') else None
            }
        }
        # Try to parse JSON out of content
        try:
            parsed = json.loads(content)
            reframes = parsed.get('reframes')
            support = parsed.get('support')
            if isinstance(reframes, list) and support:
                return {"reframes": reframes, "support": support}, raw_response
        except json.JSONDecodeError:
            # fallback: try to extract JSON substring
            start = content.find('{')
            end = content.rfind('}')
            if start != -1 and end != -1 and end > start:
                try:
                    parsed = json.loads(content[start:end+1])
                    return {"reframes": parsed.get('reframes', []), "support": parsed.get('support','')}, raw_response
                except Exception:
                    pass
        # As a last fallback, return the whole content as a single reframe
        return {"reframes": [content.strip()], "support": ""}, raw_response
    except Exception as e:
        print(f"LLM call failed: {e}")
        import traceback
        traceback.print_exc()
        return None, None

def detect_styles_with_llm(text: str) -> tuple:
    """Detect unhelpful thinking styles using OpenAI if API key is available.
    
    Returns a tuple: (detected_styles, raw_api_response)
    Returns (None, None) if API key is not available.
    """
    openai_key = os.environ.get('OPENAI_API_KEY')
    if not openai_key:
        return None, None
    
    try:
        import openai
        openai.api_key = openai_key
        prompt = """You are a cognitive therapist expert at identifying unhelpful thinking patterns (cognitive distortions).

Analyze the following thought and identify ONLY the unhelpful thinking styles that are clearly and strongly present. Be selective - only include styles you are confident about (score 4-5). Do not list styles just because they might apply.

The styles to consider are:
1. All-or-Nothing Thinking (black-and-white, no middle ground)
2. Catastrophizing (expecting worst outcome without evidence)
3. Overgeneralizing (making broad conclusions from single events)
4. Mind Reading (assuming what others are thinking)
5. Personalization (blaming yourself for external events)
6. Should Statements (rigid rules about behavior)
7. Emotional Reasoning (assuming something is true because it feels true)
8. Fortune Telling (predicting the future negatively without evidence)
9. Labeling (assigning rigid labels to self or others)
10. Mental Filtering (focusing only on negative details)
11. Disqualifying the Positive (dismissing positive experiences as exceptions)
12. Magnification/Minimization (exaggerating negatives or shrinking positives)
13. Jumping to Conclusions (making negative assumptions without evidence)
14. Blame (blaming others or yourself without considering all factors)
15. Rumination/Worry (repetitively going over problems without solutions)
16. Catastrophising (viewing something as awful or intolerable)

User thought:
"{text}"

Return a JSON array of identified styles. Each item should have:
- "style": id (lowercase, underscore-separated: all_or_nothing, catastrophizing, overgeneralizing, mind_reading, personalization, shoulds, emotional_reasoning, fortune_telling, labeling, mental_filtering, disqualifying_positive, magnification_minimization, jumping_to_conclusions, blame, rumination, catastrophising)
- "label": display name as listed above
- "description": 1-2 sentence explanation of why this thinking style clearly applies
- "evidence": array of 1-3 key phrases from the thought that triggered this detection
- "score": confidence score 4-5 (only include if you're confident)

If no styles are clearly present with high confidence, return an empty array []. Return ONLY valid JSON array, no other text."""
        
        model = os.environ.get('OPENAI_MODEL', 'gpt-3.5-turbo')
        resp = openai.ChatCompletion.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
            temperature=0.5,
        )
        content = resp['choices'][0]['message']['content']
        raw_response = {
            "prompt": prompt,
            "model": model,
            "api_response": {
                "choices": resp.get('choices', []),
                "usage": resp.get('usage', {}),
                "model": resp.get('model'),
                "id": resp.get('id'),
                "created": resp.get('created'),
                "finish_reason": resp['choices'][0].get('finish_reason') if resp.get('choices') else None
            }
        }
        
        # Try to parse JSON array
        try:
            parsed = json.loads(content)
            if isinstance(parsed, list):
                # Validate structure and sort by score, filter for high confidence
                validated = []
                for item in parsed:
                    if all(k in item for k in ['style', 'label', 'description', 'evidence', 'score']):
                        # Only include if score is 4 or higher
                        if item.get('score', 0) >= 4:
                            validated.append(item)
                validated.sort(key=lambda x: x.get('score', 0), reverse=True)
                return validated, raw_response
        except json.JSONDecodeError:
            # Try to extract JSON array substring
            start = content.find('[')
            end = content.rfind(']')
            if start != -1 and end != -1 and end > start:
                try:
                    parsed = json.loads(content[start:end+1])
                    if isinstance(parsed, list):
                        validated = [item for item in parsed if item.get('score', 0) >= 4]
                        validated.sort(key=lambda x: x.get('score', 0), reverse=True)
                        return validated, raw_response
                except Exception:
                    pass
        return None, raw_response
    except Exception as e:
        print(f"LLM style detection failed: {e}")
        import traceback
        traceback.print_exc()
        return None, None