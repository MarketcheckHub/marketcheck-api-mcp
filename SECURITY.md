# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in the MarketCheck MCP Server, please report it responsibly.

**Do not open a public GitHub issue for security vulnerabilities.**

Instead, email [support@marketcheck.com](mailto:support@marketcheck.com) with:

- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Any suggested fixes (optional)

We will acknowledge your report within 48 hours and provide a timeline for a fix.

## API Key Safety

- Never commit your `MARKETCHECK_API_KEY` to version control
- Use environment variables or secret management tools
- Rotate your API key if you suspect it has been exposed
- Avoid running the server with debug logging in production, as API parameters may be logged

## Supported Versions

| Version | Supported |
|---------|-----------|
| 2.x     | Yes       |
