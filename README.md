# Headroom

Headroom tells you when AI usage limits reset. It is a Telegram bot that pushes confirmed resets, permanent limit changes and new models for AI coding tools to a chat or group. The website shows the same data and offers it as a free read-only JSON API, Atom and RSS feeds, and Shields.io badges. This repository is the public side of the project: documentation, the open data export and the script that builds it. The bot and website source code are not published here.

- Website: <https://headroomai.dev>
- Telegram bot: <https://t.me/headroomaibot>
- Telegram channel: <https://t.me/headroomai>
- API docs: <https://headroomai.dev/developers> (and [docs/api.md](docs/api.md))
- About and method: <https://headroomai.dev/about>
- Privacy: <https://headroomai.dev/privacy>

## Vendors covered

Reset data comes from independent public trackers; Headroom filters and merges their records, credits the trackers, and links to their sites. Please keep that credit if you republish the numbers (see [ATTRIBUTION.md](ATTRIBUTION.md)).

| Vendor | Maker | Tracked | Source trackers |
| --- | --- | --- | --- |
| Claude | Anthropic | resets, limit changes, models, news, releases | [claude-resets.com](https://claude-resets.com), [claude-reset.com](https://claude-reset.com) |
| Codex | OpenAI | resets, limit changes, models, news, releases | [codex-resets.com](https://codex-resets.com), [claude-resets.com](https://claude-resets.com) |
| Gemini | Google | resets, limit changes, models | [gemini-resets.com](https://gemini-resets.com), [agyresets.com](https://agyresets.com) |
| Grok | xAI | resets, limit changes, models | [grok.si-resets.com](https://grok.si-resets.com) |
| Kimi | Moonshot AI | resets, limit changes | [kimi-resets.com](https://kimi-resets.com) |
| GLM | Z.ai | resets, limit changes, models | [glm-resets.com](https://glm-resets.com) |
| Qwen | Alibaba | resets, limit changes, models | [qwen-resets.com](https://qwen-resets.com) |
| Muse Code | Meta | resets, limit changes, models | [musecode-resets.com](https://musecode-resets.com) |

Data from [SI Resets](https://si-resets.com). News and releases come from OpenAI news, Anthropic release notes and GitHub releases; new models from the Google AI Studio changelog, the xAI and Z.ai release notes, and the Alibaba Cloud Model Studio and Meta model pages.

Only resets confirmed by a vendor announcement count. Unverified or held records, duplicate twins of the same event and scheduled (future) announcements are excluded. Method: <https://headroomai.dev/about>.

## Use the data

No key, no sign-up, GET and HEAD only, CORS enabled. Poll no more often than every 5 minutes and send `If-None-Match` with the last `ETag`.

```sh
# vendors, and the status of each: last reset, recent resets, stats, freshness
curl -s https://headroomai.dev/api/v1/vendors
curl -s https://headroomai.dev/api/v1/status

# permanent limit changes and news, newest first
curl -s https://headroomai.dev/api/v1/limits
curl -s https://headroomai.dev/api/v1/news

# full reset history, all vendors, newest first
curl -s https://headroomai.dev/api/v1/resets

# conditional request: HTTP 304 when nothing changed
curl -si -H 'If-None-Match: "etag-from-last-response"' https://headroomai.dev/api/v1/status
```

Feeds: [Atom](https://headroomai.dev/feeds/all.atom) and [RSS](https://headroomai.dev/feeds/all.rss) with resets, limit changes, models and announcements.

Badges (Shields.io endpoint badges, one per vendor id: `claude`, `codex`, `gemini`, `grok`, `kimi`, `glm`, `qwen`, `musecode`):

```markdown
![Claude reset](https://img.shields.io/endpoint?url=https%3A%2F%2Fheadroomai.dev%2Fbadge%2Fclaude.json)
![Codex reset](https://img.shields.io/endpoint?url=https%3A%2F%2Fheadroomai.dev%2Fbadge%2Fcodex.json)
![Gemini reset](https://img.shields.io/endpoint?url=https%3A%2F%2Fheadroomai.dev%2Fbadge%2Fgemini.json)
![Grok reset](https://img.shields.io/endpoint?url=https%3A%2F%2Fheadroomai.dev%2Fbadge%2Fgrok.json)
![Kimi reset](https://img.shields.io/endpoint?url=https%3A%2F%2Fheadroomai.dev%2Fbadge%2Fkimi.json)
![GLM reset](https://img.shields.io/endpoint?url=https%3A%2F%2Fheadroomai.dev%2Fbadge%2Fglm.json)
![Qwen reset](https://img.shields.io/endpoint?url=https%3A%2F%2Fheadroomai.dev%2Fbadge%2Fqwen.json)
![Muse Code reset](https://img.shields.io/endpoint?url=https%3A%2F%2Fheadroomai.dev%2Fbadge%2Fmusecode.json)
```

Full reference: [docs/api.md](docs/api.md), [docs/badges.md](docs/badges.md).

## Open data

[`data/`](data/) holds snapshots of the public API as plain files: `resets.json` / `resets.csv`, `limits.json` / `limits.csv`, `models.json` and `metadata.json`. The files contain record IDs, vendor and date fields, and source links. Each dataset has its own columns. The texts of posts and announcements are not included: their authors own them, so follow the `url` to read a post. When `DATA_AUTOCOMMIT` is enabled, a GitHub Actions workflow refreshes the files daily at 06:17 UTC and commits data changes. Columns and limits are described in [data/README.md](data/README.md).

```sh
# all Claude resets, newest first
python3 -c 'import json; print(*[r["at"] for r in json.load(open("data/resets.json"))["data"] if r["vendor"] == "claude"], sep="\n")'
```

Headroom's own contributions are licensed under CC BY 4.0. Source-supplied values, including `scope` and source dates and times in `at`, retain their sources' terms. These include CC BY 4.0 from claude-resets.com for its records. See [LICENSE-DATA](LICENSE-DATA). The code in `scripts/` and `.github/` is licensed under MIT. See [LICENSE-CODE](LICENSE-CODE).

Credit line to copy:

```text
Compiled by Headroom (https://headroomai.dev) from the public trackers listed at https://headroomai.dev/about and official vendor posts. Includes data from claude-resets.com, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), filtered and merged by Headroom. Data from SI Resets (https://si-resets.com). Data from Claude Code Resets (https://claude-reset.com).
```

## Feedback

Open an [issue](../../issues) for a wrong date, a missing reset, or a vendor you would like added. For data corrections, include a link to the official post. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Not affiliated

Headroom is an independent project. It is not affiliated with, endorsed by or sponsored by Anthropic, OpenAI, Google, xAI, Moonshot AI, Z.ai, Alibaba Cloud, Meta or Telegram. Names are trademarks of their owners and are used only to say which product a record is about. Reset records describe observed public announcements, not official statements by any vendor; check your account for your current limits. The data is provided as is, without warranty of any kind.
