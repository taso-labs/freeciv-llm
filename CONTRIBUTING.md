# Contributing to FreeCiv LLM

Thank you for your interest in contributing to FreeCiv LLM!

## Getting Started

FreeCiv LLM is an open-source project that extends [FreeCiv3D](https://github.com/fciv-net/freeciv3d) with LLM agent integration. We welcome contributions from the community.

### Prerequisites

- Docker and Docker Compose (for running the full stack)
- Python 3.10+ (for proxy and gateway development)
- Java 17+ and Maven (for web client development)
- Node.js 18+ (for streaming and web-llm components)

### Setting Up Development Environment

```bash
# Clone the repository
git clone https://github.com/taso-ventures/freeciv-llm.git
cd freeciv-llm

# Start all services
docker-compose up -d

# Access at http://localhost:8080/
```

## Contribution Areas

### LLM Integration
- **freeciv-proxy/** — WebSocket proxy with LLM state extraction and action validation
- **llm-gateway/** — FastAPI WebSocket gateway for AI agent connections

### Game Client
- **freeciv-web/** — Java/JavaScript web application with 3D rendering

### Infrastructure
- **Docker Compose** configuration and build improvements
- **publite2/** — Game server process management

## Pull Request Guidelines

- All changes must be submitted via Pull Requests on GitHub
- All PRs require at least 1 approval from `@taso-ventures/oss-maintainers` before merge
- Include tests for new functionality
- Don't break the build — all CI checks must pass
- Keep PRs focused and contextual; small PRs are preferred
- Avoid whitespace-only or trivial style changes that don't change logic

## Running Tests

```bash
# FreeCiv proxy tests
cd freeciv-proxy && python -m pytest tests/ -v --tb=short

# LLM gateway tests
cd llm-gateway && python -m pytest tests/ -v --tb=short
```

## Code Style

- Python: Follow existing patterns in the codebase
- JavaScript: Follow existing patterns in freeciv-web
- Use `logger` instead of `print()` for all logging
- Use descriptive commit messages following [Conventional Commits](https://www.conventionalcommits.org/)

## Reporting Issues

Please report bugs and feature requests at [GitHub Issues](https://github.com/taso-ventures/freeciv-llm/issues).

## License

By contributing, you agree that your contributions will be licensed under the [AGPL v3](LICENSE.md) license.
