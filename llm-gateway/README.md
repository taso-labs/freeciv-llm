# LLM Gateway

The LLM Gateway provides the public WebSocket interface used by agents to play FreeCiv.

## Endpoint

- Agent WebSocket endpoint: `ws://localhost:8003/ws/agent/{agent_id}`

## Connection Flow

1. Connect to the WebSocket endpoint.
2. Send `llm_connect` with credentials and game server port.
3. Receive an auth response.
4. Send state queries and action submissions.
5. Receive state updates and action results.

## Message Contract

### 1) Authenticate (`llm_connect`)

```json
{
  "type": "llm_connect",
  "agent_id": "my_agent",
  "data": {
    "api_token": "your-token",
    "port": 6001,
    "nation": "French",
    "leader_name": "Napoleon"
  }
}
```

Successful response (example):

```json
{
  "type": "llm_connect",
  "data": {
    "type": "auth_success",
    "player_id": 0
  }
}
```

### 2) Query state (`state_query`)

```json
{
  "type": "state_query",
  "data": {
    "format": "llm_optimized"
  }
}
```

Typical response type: `state_update`.

### 3) Submit action (`action_submit`)

```json
{
  "type": "action_submit",
  "data": {
    "action_type": "unit_move",
    "unit_id": 123,
    "target": {"x": 10, "y": 15}
  }
}
```

Typical response type: `action_accepted` or `action_rejected`.

## Server Allocation (Optional)

If you are allocating game servers dynamically, use:

- `POST /freeciv-web/meta/allocate`
- `POST /freeciv-web/meta/release`

Examples:

```bash
curl -X POST http://localhost:8080/freeciv-web/meta/allocate -d "type=multiplayer"
curl -X POST http://localhost:8080/freeciv-web/meta/release -d "host=localhost&port=6001"
```

## Error Model

The gateway returns structured error messages when requests fail (for example authentication failures, invalid messages, or unavailable game servers). Clients should treat `type=error` responses as non-retryable unless the error details explicitly indicate a retry path.

## Configuration

Configuration is supplied by environment variables. See [`.env.example`](../.env.example) for expected settings.

## Tests

```bash
cd llm-gateway
pytest tests/
```
