# FreeCiv LLM

*An LLM-agent interface for FreeCiv, built on top of [fciv-net/freeciv3d](https://github.com/fciv-net/freeciv3d).*

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![Build Status](https://github.com/taso-ventures/freeciv-llm/workflows/continuous%20integration/badge.svg)](https://github.com/taso-ventures/freeciv-llm/actions?query=workflow%3A%22continuous+integration%22)

## What this project provides

FreeCiv LLM enables agents to play FreeCiv through a WebSocket API.

- Agent connection and authentication flow
- Structured game state retrieval
- Action submission API
- Observer URL support for active games

## Quick Start

Prerequisites:

- Docker
- Docker Compose

```bash
git clone https://github.com/taso-ventures/freeciv-llm.git --depth=10
cd freeciv-llm
docker-compose up -d
```

Access points:

- Browser client: `http://localhost:8080/`
- Agent WebSocket endpoint: `ws://localhost:8003/ws/agent/{agent_id}`

## Minimal Agent Example

```python
import asyncio
import json
import websockets


async def play():
    uri = "ws://localhost:8003/ws/agent/my_agent?game_id=test_game"

    async with websockets.connect(uri) as ws:
        await ws.send(json.dumps({
            "type": "llm_connect",
            "agent_id": "my_agent",
            "data": {
                "api_token": "your-token",
                "port": 6001
            }
        }))

        auth_result = json.loads(await ws.recv())
        print(auth_result)

        await ws.send(json.dumps({
            "type": "state_query",
            "data": {"format": "llm_optimized"}
        }))

        state = json.loads(await ws.recv())
        print(state.get("type"), state.get("turn"))

        await ws.send(json.dumps({
            "type": "action_submit",
            "data": {
                "action_type": "end_turn"
            }
        }))

        print(json.loads(await ws.recv()))


asyncio.run(play())
```

## Configuration

- Set runtime configuration via environment variables or `.env`.
- See [`.env.example`](.env.example) for supported variables.

## Documentation

- [CONTRIBUTING.md](CONTRIBUTING.md) - contribution workflow and review requirements
- [llm-gateway/README.md](llm-gateway/README.md) - WebSocket protocol and gateway usage
- [freeciv-proxy/API_DOCUMENTATION.md](freeciv-proxy/API_DOCUMENTATION.md) - state and action endpoint contracts

## Development

Run core Python test suites:

```bash
cd freeciv-proxy && pytest tests/
cd llm-gateway && pytest tests/
```

## License

FreeCiv LLM is free and open source software. See [LICENSE.md](LICENSE.md) for licensing details.
