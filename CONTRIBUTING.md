# Contributing to MarketCheck MCP Server

Thanks for your interest in contributing! Here's how to get started.

## Development Setup

```bash
git clone https://github.com/marketcheck/marketcheck-api-mcp.git
cd marketcheck-api-mcp
uv sync
export MARKETCHECK_API_KEY=your_api_key_here
python server.py --debug
```

## Making Changes

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Make your changes
4. Test with `python server.py --debug`
5. Commit with a descriptive message
6. Push to your fork and open a pull request

## Pull Request Guidelines

- Keep changes focused — one feature or fix per PR
- Update documentation if you're adding or changing tool parameters
- Follow existing code style and patterns
- Add or update docstrings for new functions and classes

## Adding a New Tool

The server follows a consistent pattern. To add a new MCP tool:

1. Create a service in `services/` that inherits from `BaseService`
2. Create the tool registration in `tools/` following the `register_*_tools()` pattern
3. Optionally create a resource in `resources/` for metadata
4. Register your tools and resources in `server.py`
5. Add documentation in `docs/`

## Reporting Bugs

Open a GitHub issue with:

- Steps to reproduce
- Expected vs actual behavior
- Server version and transport mode (STDIO or HTTP)
- MCP client being used (Claude Desktop, Cursor, etc.)

## Questions?

Open a discussion or reach out at [support@marketcheck.com](mailto:support@marketcheck.com).
