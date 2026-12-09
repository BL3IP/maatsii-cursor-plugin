# Changelog

Format: Keep a Changelog. Dates are YYYY-MM-DD.

## Unreleased

### Added
- `FUNDING.yml` links to the support section on maatsii.com.
- `FUNDING.yml` and a Support section in the README.

## 1.1.0

2026-12-09

### Added
- Local mode with Lemonade: a rule, a skill and an OpenAI client example for reading Maatsii charts with a local vision model.
- CI check for the manifests, `mcp.json`, dashes and links.
- `CHANGELOG.md`, `SECURITY.md` and shared `data/facts.json` and `data/links.json`.

### Changed
- Manifests use only the fields in Cursor's plugin schema. `logo` replaces `icon`. Homepage is `https://maatsii.com`.
- The analysis skill is a flat list with the 11 section names the connector prints.
- README rewritten with an Add to Cursor button and a link to the canonical connector docs.

### Fixed
- `.cursor-plugin/plugin.json` was not valid JSON.

### Removed
- The Cursor Marketplace sentence. The plugin is not listed there.

## 1.0.0

2026-09-02

- First version: `mcp.json`, plugin manifest, logo and README for the registry listing.
