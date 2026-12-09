---
name: maatsii-lemonade-local
description: Run Maatsii chart analysis against a local AMD Lemonade vision model. Use when the user asks for local mode, Lemonade, on-device vision, or private chart reads. Keep the remote Maatsii MCP endpoint unchanged.
---

# Local mode with Lemonade

Use the remote Maatsii MCP at https://mcp.maatsii.com/mcp for charts and playbooks. Registry name: com.maatsii/linreg. Do not change that endpoint.

Lemonade serves the vision model. It is not an MCP replacement.

## When to use

- The user asks for local, on-device, or private chart analysis.
- The user names Lemonade or an OpenAI-compatible local server.

## Setup

1. Install Lemonade. Guide: https://lemonade-server.ai/docs/guide/install/
2. Windows: install lemonade.msi from https://github.com/lemonade-sdk/lemonade/releases/latest
3. Ubuntu: `sudo add-apt-repository ppa:lemonade-team/stable` then `sudo apt install lemonade-server`
4. Run `lemonade status`.
5. Pull a vision model. AMD's getting-started vision model is `Gemma-4-E2B-it-GGUF`.
6. Run `lemonade pull Gemma-4-E2B-it-GGUF` then `lemonade run Gemma-4-E2B-it-GGUF`.
7. If the user wants another model, take the id from `lemonade list`. Catalog: https://lemonade-server.ai/models.html

## Client

```json
{
  "base_url": "http://localhost:13305/api/v1",
  "api_key": "lemonade",
  "model": "Gemma-4-E2B-it-GGUF"
}
```

The same object is in `examples/lemonade.openai.json`. The plugin loader does not read it.

`api_key` is `lemonade` unless the user set `LEMONADE_API_KEY`. The API reference also documents `POST http://localhost:13305/v1/chat/completions`. Use the URL `lemonade status` prints when it differs.

## Analyze

1. Fetch the chart with the Maatsii MCP tools, or with `https://api.maatsii.com/{id}.jpg?raw=1&cb={fresh}`.
2. Send the JPEG bytes to Lemonade as a base64 `image_url` data URL. Spec: https://lemonade-server.ai/docs/api/openai/
3. Read EQ, R, and S rails and the printed price box from the image.
4. Match setups with the existing Maatsii playbook tools.
5. If this session cannot reach localhost, say so. Send the user to https://github.com/BL3IP/Maatsii-Charts-API. That repo is the local vision chart analyst for Maatsii images on a Lemonade model. Do not claim a cloud model call was local.
