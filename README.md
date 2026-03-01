# CBT Reframes Program

A local-first web application that helps identify and reframe unhelpful thinking styles using Cognitive Behavioral Therapy (CBT) principles. The tool detects up to 15 common cognitive distortions and provides compassionate, evidence-based reframes.

## Features

- **15 Thinking Styles Supported**: All-or-Nothing Thinking, Catastrophizing, Overgeneralizing, Mind Reading, Personalization, Should Statements, Emotional Reasoning, Fortune Telling, Labeling, Mental Filtering, Disqualifying the Positive, Magnification/Minimization, Jumping to Conclusions, Blame, and Rumination/Worry
- **Dual Detection Methods**: 
  - Rule-based heuristics (offline, no API required)
  - LLM-based detection using OpenAI (optional, for more nuanced analysis)
- **Compassionate Reframes**: Get personalized, evidence-based reframes suitable for clients to practice
- **Debug Mode**: View raw API responses for development and transparency
- **Local-First**: All data processing can happen locally without external APIs

## Quick Start

### Prerequisites
- Python 3.9+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/CBTReframesHelper.git
cd CBTReframesHelper

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r backend/requirements.txt
```

### Running Locally

**Without LLM (offline mode):**
```bash
python backend/app.py
# or
FLASK_APP=backend/app.py flask run
```

Then open `http://127.0.0.1:5000/` in your browser.

**With LLM-based analysis (requires OpenAI API key):**
```bash
export OPENAI_API_KEY="sk-your-api-key-here"
python backend/app.py
```

You can optionally specify a different model:
```bash
export OPENAI_MODEL="gpt-4"
python backend/app.py
```

## Usage

1. Enter an unhelpful thought in the text area
2. Click "Analyze"
3. View the detected thinking styles and suggested reframes
4. Expand the "LLM Status" section to see debug information and raw API responses

## Testing

```bash
pytest tests/ -v
```

## Project Structure

```
.
├── backend/
│   ├── app.py                 # Flask application
│   ├── llm.py                 # OpenAI integration
│   ├── requirements.txt        # Python dependencies
│   └── cbt/
│       └── heuristics.py      # Rule-based thinking style detection
├── frontend/
│   ├── index.html             # UI
│   ├── app.js                 # Client-side logic
│   └── styles.css             # Styling
├── data/
│   └── thinking_styles.json   # Thinking style definitions
├── tests/
│   └── test_heuristics.py     # Unit tests
├── .gitignore
├── LICENSE
├── README.md
└── PROJECT_PLAN.md
```

## Configuration

### Environment Variables

- `OPENAI_API_KEY` - Your OpenAI API key (optional)
- `OPENAI_MODEL` - OpenAI model to use (default: `gpt-3.5-turbo`)

### Never commit API keys!

The `.gitignore` file automatically excludes `.env` and `API_KEY.txt` files. Make sure to use environment variables for sensitive credentials.

## How It Works

### Rule-Based Detection (Always Available)
The system scans the input text against keywords and regex patterns defined in `thinking_styles.json` to identify potential cognitive distortions.

### LLM-Based Detection (Optional)
When an OpenAI API key is provided, the system uses GPT to perform more nuanced analysis that:
- Understands context beyond simple keyword matching
- Filters out false positives by requiring high confidence scores (4-5)
- Generates compassionate, personalized reframes

### Smart Fallback
If LLM-based reframes fail, the system gracefully falls back to rule-based reframes, ensuring the service remains functional.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Disclaimer

This tool is designed to complement professional mental health treatment, not replace it. It should be used as a learning aid for understanding CBT principles. For mental health concerns, please consult a qualified mental health professional.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.
