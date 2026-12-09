---
name: maatsii-linreg-ta
description: Read live Maatsii charts through the Maatsii MCP server and write an 11 section multi timeframe technical analysis. Use when the user asks for chart analysis, fan levels or a setup check on a futures, FX, crypto, rates, commodity, ETF or equity symbol.
---

# Maatsii LinReg TA

Server: https://mcp.maatsii.com/mcp. No API key. 10 read only tools.

## When to use

- The user asks for technical analysis of a market that Maatsii charts.
- The user asks about linear regression fans, fan levels or confluence.
- The user asks whether a setup is present on a chart.

## Steps

- Call `maatsii_chart_map` when you do not know the group or chart id.
- Call `maatsii_get_group` for the whole group, or `maatsii_get_chart` for one chart. Fetch fresh frames every turn.
- Call `maatsii_reading_guide` and `maatsii_fan_guide` once per session before the first read.
- Call `maatsii_analysis_framework` for the full text of the 11 sections, and follow it.
- Read every price off the right axis of a frame fetched this turn. Never reuse a price from an earlier turn.
- Match setups from the image yourself. `maatsii_list_setups` and `maatsii_get_setup` return the setup library. `maatsii_match_setup` is an optional hint.
- Call `maatsii_get_concept` when the user asks what a term means.
- State an invalidation level for every thesis.

## The 11 sections

1. Executive Summary / Bias
2. Higher Timeframe Context
3. Intermediate Timeframes
4. Lower Timeframes
5. Fan Line Analysis
6. Tick Structure
7. Key Levels
8. Setup Identification
9. Intermarket Context
10. Risk / Invalidations
11. Actionable Levels + Recommendation

These are the section names the connector prints. The rules for each section are in `maatsii_analysis_framework`. Setup names and playbooks are returned by the connector and are not stored in this plugin.

Not financial advice.
