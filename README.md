<img src="assets/logo.svg" width="48" alt="Maatsii logo" align="left">

# Maatsii for Cursor

Cursor plugin for the Maatsii MCP server. One click, no API key.

[![MCP registry](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fregistry.modelcontextprotocol.io%2Fv0%2Fservers%3Fsearch%3Dcom.maatsii%2Flinreg%26version%3Dlatest&query=%24.servers%5B0%5D.server.version&label=registry)](https://registry.modelcontextprotocol.io/v0/servers?search=com.maatsii) [![Server](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fmcp.maatsii.com%2Fhealthz&query=%24.version&label=server)](https://mcp.maatsii.com/healthz) [![Check](https://github.com/BL3IP/maatsii-cursor-plugin/actions/workflows/check.yml/badge.svg)](https://github.com/BL3IP/maatsii-cursor-plugin/actions/workflows/check.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE) ![Auth: none](https://img.shields.io/badge/auth-none-brightgreen)

[![Add to Cursor](https://img.shields.io/badge/Add%20to-Cursor-000000?logo=cursor)](https://cursor.com/install-mcp?name=maatsii&config=eyJ1cmwiOiJodHRwczovL21jcC5tYWF0c2lpLmNvbS9tY3AifQ%3D%3D)

Canonical connector docs: [github.com/BL3IP/maatsii-mcp](https://github.com/BL3IP/maatsii-mcp). Setup for every other client is there.

This repository does not contain the MCP server source. The server is hosted at:

```text
https://mcp.maatsii.com/mcp
```

## What you get

- 200 live chart frames in 25 groups, tick to daily: index futures, rates, FX, crypto, energy, metals, ETFs, mega caps, volatility and more.
- Annotated charts with linear regression fan rails (EQ, R, S), multi timeframe labels and every price on the right axis. Median frame age 1.2 s, measured 2026-12-09.
- 64 active setups (45 Fan, 19 Tick). Names and playbooks are returned by the connector.
- A skill that walks the model through the 11 section multi timeframe analysis.
- 10 read only tools. Your model reads the JPEG itself, not an OHLC table.

## Install in Cursor

Click Add to Cursor above. Or add this to `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "maatsii": {
      "url": "https://mcp.maatsii.com/mcp"
    }
  }
}
```

No key and no authentication. `mcp.json` and both plugin manifests in this repo point at the same URL.

## How to use

1. Confirm the connector shows 10 tools.
2. Ask for an analysis, for example: `11 section TA on all NQ charts`.
3. Or fetch one chart: `Get NQ 15M (c4) and read the fan levels off the right axis`.

### Tools

| Tool | Purpose |
| --- | --- |
| `maatsii_get_group` | Fresh charts for a group, inline JPEGs plus metadata |
| `maatsii_get_chart` | One chart by id (`c1` to `c200`) or ticker |
| `maatsii_chart_map` | The map of all 200 charts, 25 groups and aliases |
| `maatsii_reading_guide` | How to read the header, right axis, last price tag and fan labels |
| `maatsii_fan_guide` | How the fans work: centerline, rails, confluence, slope |
| `maatsii_analysis_framework` | The 11 section multi timeframe analysis structure |
| `maatsii_list_setups` | The 64 active setups (45 Fan, 19 Tick) |
| `maatsii_get_setup` | One setup by id, with its playbook |
| `maatsii_match_setup` | Optional hint matcher from what the model read |
| `maatsii_get_concept` | Short explanations of Maatsii concepts |

### Frame URLs, without an MCP client

```bash
curl -o nq.jpg "https://api.maatsii.com/c1.jpg?raw=1&cb=$(date +%s)"
```

Always use `raw=1` and a fresh `cb` value.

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

## What is in this repo

- `mcp.json`: points Cursor at `https://mcp.maatsii.com/mcp`
- `.cursor-plugin/plugin.json` and `plugin.json`: the Cursor plugin manifest, two identical copies
- `skills/maatsii-linreg-ta/`: the 11 section analysis skill
- `skills/maatsii-lemonade-local/` and `rules/`: local Lemonade guidance, applied only when the request asks for local mode
- `examples/lemonade.openai.json`: OpenAI client example for Lemonade, not loaded by the plugin
- `assets/logo.svg`: logo
- `scripts/check_repo.py`: the checks CI runs

## Registry

- Name: `com.maatsii/linreg`
- Version: see the registry badge at the top
- Endpoint: `https://mcp.maatsii.com/mcp`

## Related

- [Maatsii MCP](https://github.com/BL3IP/maatsii-mcp): the connector docs, client configs and examples.
- [Maatsii Charts API](https://github.com/BL3IP/Maatsii-Charts-API): agent docs for the frame API, plus a local AMD Lemonade vision analyst.
- [maatsii.com](https://maatsii.com) and [@MaatsiiAI](https://x.com/MaatsiiAI).

## Help

Email hello@maatsii.com. Bugs and requests: [issues](https://github.com/BL3IP/maatsii-cursor-plugin/issues).

## Support

Maatsii is free to use. [![Monthly cost](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FBL3IP%2Fmaatsii-mcp%2Fmain%2Fdata%2Fcosts.json&query=%24.summary.including_estimated_usd&prefix=%24&label=monthly%20cost&color=0f172a)](https://github.com/BL3IP/maatsii-mcp/blob/main/docs/costs.md) [![Costs covered](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FBL3IP%2Fmaatsii-mcp%2Fmain%2Fdata%2Fcosts.json&query=%24.summary.covered_pct&suffix=%25&label=costs%20covered&color=f97316)](https://github.com/sponsors/BL3IP)

[Sponsor on GitHub](https://github.com/sponsors/BL3IP). [What it costs](https://github.com/BL3IP/maatsii-mcp/blob/main/docs/costs.md). [What more compute unlocks](https://github.com/BL3IP/maatsii-mcp/blob/main/docs/compute-roadmap.md). [Get involved](https://github.com/BL3IP/maatsii-mcp/blob/main/docs/get-involved.md). [Sponsors](https://github.com/BL3IP/maatsii-mcp/blob/main/SPONSORS.md).

## Disclaimer

Not financial advice. Charts are rendered with TradingView. Maatsii is not affiliated with TradingView, Anthropic, OpenAI, xAI, Cursor, Microsoft or AMD.

## License

MIT. See [LICENSE](LICENSE).
