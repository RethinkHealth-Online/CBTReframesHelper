# Security Policy

## Reporting Security Vulnerabilities

If you discover a security vulnerability in this project, please report it responsibly and do not create public issues.

**Please email security concerns to**: [Your contact email]

Include the following in your report:
- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if available)

We will acknowledge your report within 48 hours and work on a fix promptly.

## API Key Safety

**IMPORTANT**: Never commit your OpenAI API key or any other sensitive credentials to version control.

- Use environment variables for credentials
- Copy `.env.example` to `.env` and fill it with your keys (`.env` is in `.gitignore`)
- Rotate API keys if they are accidentally exposed

## Security Best Practices

1. Keep dependencies updated: `pip install --upgrade -r backend/requirements.txt`
2. Use virtual environments for isolation
3. Run tests before deploying: `pytest tests/`
4. Never use this in production with sensitive personal health information without proper safeguards
5. If hosting publicly, implement authentication and rate limiting
6. Review the disclaimer in README.md - this is educational, not a replacement for professional help

## Compliance Notes

This tool processes user thoughts as input. If you plan to use this in a professional or clinical setting, ensure you have appropriate:
- Privacy policies in place
- Data retention policies
- User consent for any LLM processing via OpenAI
- Compliance with relevant healthcare regulations (HIPAA, GDPR, etc.)
