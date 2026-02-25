# FreeCiv Proxy API Documentation

## Overview

The FreeCiv proxy exposes HTTP endpoints for retrieving game state and legal actions.

## Base URL

- `http://localhost:8002/api/`

## Authentication

The API uses the active game session managed by the proxy. A valid running session is required for game-scoped requests.

## Endpoints

### 1) Get Game State

- **Method:** `GET`
- **Path:** `/api/game/{game_id}/state`

Query parameters:

- `player_id` (required): player perspective
- `format` (optional): `full`, `delta`, `llm_optimized` (default: `full`)
- `since_turn` (optional): required for meaningful `delta` responses

Example:

```bash
curl "http://localhost:8002/api/game/test_game_1/state?player_id=1&format=llm_optimized"
```

Response shape (example):

```json
{
  "format": "llm_optimized",
  "turn": 42,
  "phase": "movement",
  "timestamp": 1234567890.123,
  "player_perspective": 1,
  "strategic": {},
  "tactical": {},
  "economic": {}
}
```

### 2) Get Legal Actions

- **Method:** `GET`
- **Path:** `/api/game/{game_id}/legal_actions`

Query parameters:

- `player_id` (required): player perspective

Example:

```bash
curl "http://localhost:8002/api/game/test_game_1/legal_actions?player_id=1"
```

Response shape (example):

```json
[
  {
    "type": "unit_move",
    "unit_id": 1,
    "target": {"x": 11, "y": 10},
    "priority": 8
  }
]
```

## Error Responses

### 400 Bad Request

```json
{"error": "player_id parameter is required"}
```

### 404 Not Found

```json
{"error": "Game not found"}
```

### 500 Internal Server Error

```json
{"error": "Internal server error"}
```

## Client Notes

- Handle both `full` and `llm_optimized` state shapes explicitly.
- Treat missing or stale sessions as retryable only after re-establishing game session state.
- For polling workflows, use conservative polling intervals and backoff on repeated failures.
