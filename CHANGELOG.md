# Changelog

## [1.1.0](https://github.com/taso-labs/freeciv-llm/compare/freeciv-llm-v1.0.0...freeciv-llm-v1.1.0) (2026-08-12)


### Features

* initial open-source release ([26ba712](https://github.com/taso-labs/freeciv-llm/commit/26ba7124249f34fd3050ef29bf191bd4d8808018))


### Bug Fixes

* **proxy:** update tests to use renamed _normalize_agent_action ([244a409](https://github.com/taso-labs/freeciv-llm/commit/244a40957788e966a8d9f751d443f633d05664f6))
* repair failing CI workflows and test isolation ([04c04f1](https://github.com/taso-labs/freeciv-llm/commit/04c04f1d1a2dc1a8e8ccf2ad9a1c9e0a74c9e931))


### CI/CD

* fix release-please token and remove disabled CodeQL workflow ([94d07f0](https://github.com/taso-labs/freeciv-llm/commit/94d07f0d73f20b262d881e7f039e3b1d29808bb9))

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
