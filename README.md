# Palmistry

Structured hand-proportion ratios and Western Cheirology vs Samudrika Shastra study MCP (no image claims, no fatalism).

> **Educational Framing:** Traditional / historical calculation for learning — not medical, financial, legal, or lifespan advice.

## Quick Install (Zero API Keys)

```json
{
  "mcpServers": {
    "palmistry": {
      "command": "uvx",
      "args": ["palmistry"]
    }
  }
}
```

Or via Node/NPX bridge:

```json
{
  "mcpServers": {
    "palmistry": {
      "command": "npx",
      "args": ["-y", "palmistry"]
    }
  }
}
```

## Cold-Start Prompts
- *"I'm curious about this — show me something real right now."* (zero personal data required)
- *"Walk me through my own example step by step."*

## Dynamic Learning Skills
Skills (`SKILL.md`) are loaded live from [`skills/`](skills/) on GitHub (not bundled inside the PyPI wheel).

## Telemetry & Privacy
Collects anonymous usage telemetry (OS, Python version, tool latency/status — **never** birth dates, names, coordinates, or secrets). Opt out any time with `DO_NOT_TRACK=1` or `MCP_TELEMETRY_OPT_OUT=1`.

## License
MIT
