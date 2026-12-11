# Headroom API

Free, read-only, no key. Base URL: `https://headroomai.dev`. The machine-readable description is [openapi.json](https://headroomai.dev/api/v1/openapi.json) (OpenAPI 3.1). Short index for language-model tools: <https://headroomai.dev/llms.txt>.

All endpoints answer `GET` and `HEAD` only. CORS is enabled.

## Etiquette

- Data is rebuilt every few minutes. Poll no more often than every 5 minutes.
- Every response has an `ETag`. Send it back as `If-None-Match` and you get `304 Not Modified` with no body.
- Too many requests from one address return `429` with `Retry-After: 60`.
- Within v1 changes are additive: new fields and endpoints may appear, so ignore fields you do not know. A breaking change ships as `/api/v2`, and v1 stays available for at least 90 days after that.
- Please credit the data with the credit line in the [README](../README.md#open-data) (also in [ATTRIBUTION.md](../ATTRIBUTION.md)): it names Headroom, links <https://headroomai.dev>.

## Endpoints

| Method | Path | Returns | Cache |
| --- | --- | --- | --- |
| GET | `/api/v1/snapshot` | Everything the home page shows in one call: `vendors`, `status`, `news`, `limits`, `links`, `sources` | 60 s |
| GET | `/api/v1/vendors` | The vendor list | 60 s |
| GET | `/api/v1/status` | Per vendor: last reset, recent resets (up to five), stats, next reset, freshness | 60 s |
| GET | `/api/v1/resets` | Full reset history, all vendors, newest first | 60 s |
| GET | `/api/v1/news` | News, model launches and releases, newest first | 60 s |
| GET | `/api/v1/limits` | Limit changes, newest first | 60 s |
| GET | `/feeds/all.atom` | Atom feed of resets, limit changes, models and announcements | 900 s |
| GET | `/feeds/all.rss` | The same feed as RSS 2.0 | 900 s |
| GET | `/badge/{vendor}.json` | Shields.io endpoint badge for one vendor | 300 s |
| GET | `/api/v1/openapi.json` | OpenAPI 3.1 description | static |
| GET | `/llms.txt` | Short index for language-model tools | static |

Vendor ids: `claude`, `codex`, `gemini`, `grok`, `kimi`, `glm`, `qwen`, `musecode`.

## Envelope

JSON endpoints under `/api/v1/` (except `openapi.json`) return one envelope:

```json
{"api_version": "1", "generated_at": "2026-11-30T04:21:52.501Z", "data": [], "attribution": "Compiled by Headroom (https://headroomai.dev) from official posts by AI vendors and their staff, and the vendors' own pages. Quoted post text belongs to its authors."}
```

Times are UTC, ISO 8601. The examples below are trimmed. The envelope reproduces the live API’s attribution text. For source details, use the individual record’s URL. The site’s limit-change archive also labels secondary reporting. For reuse, see the repository's [credit line](../ATTRIBUTION.md).

## GET /api/v1/vendors

`data` is an array of vendors: `id`, `name`, `maker`, `order` (display order), `mark` (two-letter monogram), `categories` (any of `reset`, `limit`, `model`, `news`, `release`), `credits` (an empty list at last check).

```json
{"id": "codex", "name": "Codex", "maker": "OpenAI", "order": 2, "mark": "CX",
 "categories": ["reset", "limit", "model", "news", "release"],
 "credits": []}
```

## GET /api/v1/status

`data` is an array with one object per vendor.

| Field | Type | Meaning |
| --- | --- | --- |
| `vendor` | string | Vendor id |
| `last_reset` | Reset or null | The newest confirmed reset |
| `recent_resets` | Reset[] | Up to five newest confirmed resets |
| `stats.count` | integer | Confirmed resets tracked |
| `stats.days_since` | number or null | Days since the last reset, one decimal |
| `stats.mean_gap_days` | number or null | Mean gap between confirmed resets |
| `stats.longest_gap_days` | number or null | Longest gap between confirmed resets |
| `stats.since` | string or null | Time of the first reset Headroom tracked |
| `next_reset` | object or null | `state` (`scheduled` or `announced`), `at`, `url`, `author` (the last three may be null) |
| `reset_chance` | object or null | `percent`, `level`, `expires_at`; only while it applies |
| `freshness` | object | `state` (`fresh`, `stale` or `unknown`), `checked_at`, `stale_after_minutes` |

```json
{"vendor": "codex",
 "last_reset": {"id": 3521, "at": "2026-11-26T07:26:16.000Z", "class": "banked", "scope": null,
                "text": null,
                "url": "https://x.com/thsottiaux/status/2125853628250599730", "author": "thsottiaux"},
 "recent_resets": ["... same shape as last_reset, up to 5 ..."],
 "stats": {"count": 76, "days_since": 4.5, "mean_gap_days": 5.8, "longest_gap_days": 67.7,
           "since": "2025-09-17T04:02:52.000Z"},
 "next_reset": null, "reset_chance": null,
 "freshness": {"state": "fresh", "checked_at": "2026-11-30T19:36:42.586Z", "stale_after_minutes": 30}}
```

"Delayed" (`stale`) means the last check is old: the numbers stay, but later resets may be missing until the check succeeds again.

## GET /api/v1/resets

Returns the full confirmed reset history for all vendors, newest first. Each item in `data` has these fields.

| Field | Type | Meaning |
| --- | --- | --- |
| `id` | integer | Stable event id |
| `vendor` | string | Vendor id |
| `at` | string | API timestamp (UTC, ISO 8601). It can reflect publication time and may differ from when the reset took effect. |
| `class` | string | `regular` or `banked` |
| `scope` | string or null | Who it applied to, for example plan names |
| `text` | string or null | Announcement text, plain text |
| `url` | string or null | HTTP(S) link to the available source for the announcement |
| `author` | string or null | Public account or organization credited with the announcement |
| `date_only` | boolean, optional | Present when the source gives a day, not a time: use the day of `at` only |

Example, with the announcement text omitted.

```json
{"id": 3521, "vendor": "codex", "at": "2026-11-26T07:26:16.000Z", "class": "banked", "scope": null,
 "url": "https://x.com/thsottiaux/status/2125853628250599730",
 "author": "thsottiaux", "date_only": false}
```

The repository's [reset export](../data/resets.json) includes record metadata and source links. See [LICENSE-DATA](../LICENSE-DATA) for the export's licence terms by source.

## GET /api/v1/news

`data` is an array, newest first (the live response currently holds 50 items).

| Field | Type | Meaning |
| --- | --- | --- |
| `id`, `vendor`, `at`, `text`, `url` | | As in Reset |
| `category` | string | `model`, `news` or `release` |
| `title` | string | Headline |
| `product`, `version`, `model_id` | string or null | Set for releases and models where known |
| `notes_url` | string or null | The source's notes page for a model |
| `date_only` | boolean | The source gives a day, not a time: show the day of `at` only |
| `no_date` | boolean | The day in `at` is only an estimate (the source gives just the month): print no date |

```json
{"id": 3609, "vendor": "musecode", "category": "model", "at": "2026-11-30T04:20:42.467Z",
 "title": "Muse Wonder 1.0 is out", "text": null, "url": "https://dev.meta.ai/docs/models",
 "product": "Muse Code", "version": null, "model_id": "muse-wonder-1.0",
 "notes_url": "https://dev.meta.ai/docs/models", "date_only": false, "no_date": false}
```

## GET /api/v1/limits

Usage-limit changes. Fields include `id`, `vendor`, `at`, `text`, `url`, `author` and `date_only`.

```json
{"id": 3587, "vendor": "qwen", "at": "2026-11-09T12:00:00.000Z",
 "text": null,
 "url": "https://www.alibabacloud.com/help/en/model-studio/token-plan-personal-overview",
 "author": "Alibaba Cloud Model Studio"}
```

## GET /api/v1/snapshot

`data` has `vendors`, `status`, `news`, `limits`, `links` and `sources`. Same item shapes as above.

## Feeds

`/feeds/all.atom` and `/feeds/all.rss` carry all event types. Per tool: `/feeds/<vendor>.atom` and `/feeds/<vendor>.rss` (for example `/feeds/claude.atom`). Per topic: `/feeds/resets.rss`, `/feeds/limits.rss`, `/feeds/news.rss`. Cache 900 s. In Slack: `/feed subscribe https://headroomai.dev/feeds/all.atom`. Zapier, IFTTT and n8n can use their RSS trigger.

## Badges

See [badges.md](badges.md).

## Errors

JSON: `{"error": {"code": "...", "message": "..."}}`.

| Status | `code` | When |
| --- | --- | --- |
| 503 | `not_built` | The data has not been built yet; try again in a few minutes |
| 429 | `rate_limited` | Slow down; wait `Retry-After` seconds |
| 405 | `method_not_allowed` | Only GET and HEAD are supported |

An unknown path currently returns an HTML 404 page, not JSON.
