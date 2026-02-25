# Changelog

## [1.0.0](https://github.com/taso-ventures/freeciv-llm/releases/tag/v1.0.0) (2026-02-25)

Initial open-source release. Forked from [fciv-net/freeciv3d](https://github.com/fciv-net/freeciv3d) with LLM agent integration layer.

### Features

* **LLM Gateway** — WebSocket API for external LLM agents to control FreeCiv games
* **State Extraction** — Real-time game state serialization for agent consumption
* **Action Validation** — Server-side validation of agent actions with legal move checking
* **Observer Mode** — Multi-perspective game observation via iframe embedding
* **Dynamic Server Allocation** — Concurrent game support with automatic port management
* **Session Resumption** — Reconnection support for long-running LLM matches
* **Docker Compose** — Single-command local development setup
