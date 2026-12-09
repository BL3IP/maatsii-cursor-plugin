# Maatsii — LinReg MCP (Cursor plugin wrapper)

Public wrapper for the **Maatsii** remote MCP server. This repository does **not** contain the MCP server source code. The live server runs at:

**https://mcp.maatsii.com/mcp**

Streamable HTTP · no API key · no auth

## What it does

Maatsii is a vision-first technical analysis MCP for markets:

- **200 live chart frames** across **25 groups** (index futures, rates, FX, crypto, energy, metals, ETFs, mega-cap, volatility, and more)
- Live charts (median frame age 1.2 s, measured 2026-12-09) with LinReg fan rails (EQ / R / S), multi-timeframe labels, and every price on the right axis
- **64 active setups** (45 Fan + 19 Tick) plus an **11-section multi-timeframe TA** framework
- Your AI reads annotated JPEG charts directly (not OHLC tables)

Website: [maatsii.com](https://maatsii.com)

## How to configure

### Cursor (recommended)

Add a remote MCP server pointing at the hosted endpoint (no key):

```json
{
  "mcpServers": {
    "maatsii": {
      "url": "https://mcp.maatsii.com/mcp"
    }
  }
}
```

Or install the **Maatsii** plugin from the Cursor Marketplace (this repo’s `mcp.json` / `plugin.json` wire the same URL).

### Claude Code

```bash
claude mcp add --transport http maatsii https://mcp.maatsii.com/mcp
```

### Claude Desktop / other stdio bridges

```json
{
  "mcpServers": {
    "maatsii": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://mcp.maatsii.com/mcp"]
    }
  }
}
```

### ChatGPT / VS Code / other MCP clients

Add remote connector URL: `https://mcp.maatsii.com/mcp` · authentication: **none**.

## How to use

1. Confirm the connector exposes **10 tools**.
2. Ask for an analysis, for example: `11-section TA on all NQ charts`.
3. Or fetch one pane: `Get NQ 15M (c4) and read the fan levels off the right axis`.

### Tools

| Tool | Purpose |
| --- | --- |
| `maatsii_get_group` | Fresh charts for a group (inline JPEGs + URLs) |
| `maatsii_get_chart` | One chart by id (`c1`–`c200`) or ticker (`NQ_100T`) |
| `maatsii_chart_map` | 200-chart / 25-group map and aliases |
| `maatsii_reading_guide` | Right axis, last-price tag, fan labels |
| `maatsii_fan_guide` | EQ / R / S rails, confluence, slope |
| `maatsii_analysis_framework` | 11-section MTF TA structure |
| `maatsii_list_setups` | 64 active setups (45 Fan + 19 Tick) |
| `maatsii_get_setup` | Full playbook for one setup id |
| `maatsii_match_setup` | Optional hint matcher from vision features |
| `maatsii_get_concept` | Short methodology explanations |

### Frame URLs (optional, no MCP client required)

```bash
curl -o nq.jpg "https://api.maatsii.com/c1.jpg?raw=1&cb=$(date +%s)"
```

Always use `?raw=1` and a fresh `cb=` cachebuster.

## Local mode with Lemonade

Local mode sends Maatsii chart JPEGs to a vision model on your machine. The remote MCP server stays `https://mcp.maatsii.com/mcp`. Registry name: `com.maatsii/linreg`. This plugin does not change that endpoint.

Lemonade is an OpenAI-compatible local server. Server: [github.com/lemonade-sdk/lemonade](https://github.com/lemonade-sdk/lemonade). AMD Lemonade Developer Challenge: [join the challenge](https://www.amd.com/en/developer/resources/technical-articles/2026/join-the-lemonade-developer-challenge.html).

### Install Lemonade and pick a vision model

Install guide: [lemonade-server.ai/docs/guide/install](https://lemonade-server.ai/docs/guide/install/).

Windows: install [`lemonade.msi`](https://github.com/lemonade-sdk/lemonade/releases/latest/download/lemonade.msi).

Ubuntu:

```bash
sudo add-apt-repository ppa:lemonade-team/stable
sudo apt install lemonade-server
```

Check the server. Pull a vision model. Start it.

```bash
lemonade status
lemonade pull Gemma-4-E2B-it-GGUF
lemonade run Gemma-4-E2B-it-GGUF
```

`Gemma-4-E2B-it-GGUF` is the vision model in AMD's Lemonade getting-started playbook. Run `lemonade list` and use an id from that list if you want a different vision model. Catalog: [lemonade-server.ai/models.html](https://lemonade-server.ai/models.html).

### Example OpenAI client config

This block is an OpenAI client config. It is not a Cursor plugin manifest field. `mcp.json` stays pointed at Maatsii.

```json
{
  "base_url": "http://localhost:13305/v1",
  "api_key": "lemonade",
  "model": "Gemma-4-E2B-it-GGUF"
}
```

The same fields are in `examples/lemonade.openai.json`. The plugin loader does not read that file.

`api_key` is required by the OpenAI client. A default Lemonade server does not check it. Lemonade's README marks `lemonade` as required but unused. Use a real key only if you set `LEMONADE_API_KEY` on the server.

The Lemonade API reference uses `http://localhost:13305/v1` as the OpenAI client base URL. Lemonade also serves `/api/v1`. Use the URL `lemonade status` prints when it differs.

Send the chart JPEG as a base64 `image_url` data URL on that chat completions call. Spec: [OpenAI-compatible API](https://lemonade-server.ai/docs/api/openai/).

### How analysis runs

1. Fetch charts with the Maatsii MCP tools, or with `https://api.maatsii.com/{id}.jpg?raw=1&cb={fresh}`.
2. Send those JPEG bytes to the Lemonade vision model on the machine where Lemonade is running.
3. Read the fan rails and the prices on the right axis from the image.
4. Use the existing setup and framework tools for the playbook.

Cursor plugin manifests have no model-provider field. Do not put the Lemonade URL in `mcp.json`. A cloud agent cannot call `localhost` on your PC. Run the local call on that PC.

Companion project: [Maatsii-Charts-API](https://github.com/BL3IP/Maatsii-Charts-API/tree/main/lemonade). That repo is the local vision chart analyst that reads Maatsii chart images with a Lemonade-served vision model.

## What’s in this repo

- `mcp.json` — points Cursor at `https://mcp.maatsii.com/mcp`
- `plugin.json` / `.cursor-plugin/` — Cursor plugin manifest
- `skills/` — optional skill instructions for agents
- `rules/`: local Lemonade guidance, applied only when the request asks for local mode
- `examples/lemonade.openai.json`: OpenAI client example for Lemonade, not loaded by the plugin
- `assets/logo.svg` — logo
- `LICENSE` — MIT

Server source stays private / hosted. This public repo exists so registries and Copilot can show a clear README and repository URL.

## Official registry

- Name: `com.maatsii/linreg`
- Version: `1.5.2`
- Endpoint: `https://mcp.maatsii.com/mcp`

## License

MIT
