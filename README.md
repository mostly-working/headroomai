# Headroom

A dashboard for the AI coding subscriptions you use. See when usage limits might reset, compare what each subscription includes, and follow plan changes and model releases across eight providers.

[Open Headroom](https://headroomai.dev/) · [Compare plans](#compare-ai-coding-plans) · [Browse benchmarks](#ai-model-benchmarks) · [Connect alerts and feeds](#connect-alerts-and-feeds) · [Use the API](#use-the-data)

<a href="https://headroomai.dev/">
  <picture>
    <source media="(max-width: 600px)" srcset="docs/img/tour-mobile.png">
    <img src="docs/img/tour-home.png" alt="Headroom homepage with recent resets, a provider picker and the complete first row of Claude and Codex cards.">
  </picture>
</a>

Screenshots and examples captured December 10, 2026 (Pacific time). Pick your providers to see their last announced reset, next-reset estimate and reset history.

## When might Claude or Codex limits reset?

Headroom’s AI usage-limit reset tracker covers extra resets announced by providers. These restore part or all of a usage allowance outside the plan’s usual cycle. On the [Claude reset dashboard](https://headroomai.dev/claude) and [Codex reset dashboard](https://headroomai.dev/codex), you can see the chance of another reset within **7 or 30 days** and a rough date estimated from past resets.

[![Claude dashboard close-up showing the last reset date, next-reset probabilities, Headroom and the usual gap between resets](docs/img/tour-forecast.png)](https://headroomai.dev/claude)

In the December 10 capture, Claude was at **36% within 7 days** and **85% within 30 days**. The **Headroom** figure answers a separate question. It estimates the extra usage past resets added for someone who reached the limit before each reset. Open a marked day on the live page to see the announcement and who it applied to. A **banked reset** can be redeemed during the provider’s stated window. Your provider account shows your remaining quota.

## Track AI plan and usage-limit changes

[Limit changes](https://headroomai.dev/limits) puts upcoming changes beside the dated history. See when a price increase takes effect, when a provider raises a usage limit or when purchased credits start expiring. Select your providers and open a row for its source.

[![Limit changes with a scheduled Gemini API price change and recent Gemini and Claude changes](docs/img/tour-limits.png)](https://headroomai.dev/limits)

[Activity](https://headroomai.dev/activity) brings those changes together with [resets](https://headroomai.dev/resets) and [model news and releases](https://headroomai.dev/news).

## Compare AI coding plans

Open the [AI coding plan comparison](https://headroomai.dev/compare?c=claude,codex,gemini) and choose up to three providers. See plan prices, published usage windows, recent limit changes and reset estimates side by side. Share the URL to share the selection. For a closer look, open [Claude vs. Codex plans and limits](https://headroomai.dev/compare/claude-vs-codex).

[![Claude, Codex and Gemini compared side by side on plan pricing, usage windows, resets and limit changes](docs/img/tour-compare.png)](https://headroomai.dev/compare?c=claude,codex,gemini)

### Find a plan within your budget

On [Plans and prices](https://headroomai.dev/compare/plans#ladder), pick a monthly budget and optionally require a coding agent. In the December 10 example, **Up to $25** with the agent toggle returned **15 plans**. The table also tells you which plans publish a numerical allowance.

[![Plan finder with Up to $25 and Includes the coding agent selected](docs/img/tour-plans.png)](https://headroomai.dev/compare/plans#ladder)

Explore individual options in the [Claude plans](https://headroomai.dev/claude/plans) and [Codex plans](https://headroomai.dev/codex/plans) breakdowns, or open [Tools](https://headroomai.dev/tools) for the full set of comparisons.

## AI model benchmarks

In the [benchmark comparison](https://headroomai.dev/tools/benchmarks#scores), choose a score column to rank models for the work you care about. The screenshot shows **LiveBench Coding sorted highest first**. In the scores retrieved December 8, GPT-6.2 Astra scored 91.9 and Gemini 4 Carbon scored 91.0. Sort by agentic work, reasoning or web development for a different ranking.

[![AI model benchmarks ranked from highest to lowest LiveBench Coding score](docs/img/tour-benchmarks.png)](https://headroomai.dev/tools/benchmarks#scores)

Benchmark sources are [LiveBench](https://livebench.ai/), [Epoch AI’s Capabilities & Benchmarking data](https://epoch.ai/benchmarks/about) and [LMArena’s leaderboard dataset](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Headroom matches model names across sources and rounds displayed values where applicable. See the [dataset versions and credits](https://headroomai.dev/tools/benchmarks#sources).

## API pricing and cost calculator

The [API pricing calculator](https://headroomai.dev/compare/models#models) lets you filter by provider and model name, compare context windows and token prices, and enter monthly input and output volumes. In this example, Gemini Flash models are filtered under a workload of **50 million input and 10 million output tokens**. The example uses API prices checked December 1. The [Gemini change log](https://headroomai.dev/limits?v=gemini) lists a scheduled Flash API price increase for January 1, 2027.

[![API price calculator filtered to Gemini Flash with a monthly cost column](docs/img/tour-calculator.png)](https://headroomai.dev/compare/models#models)

## Headroom on your phone

Open the [mobile dashboard](https://headroomai.dev/) in your phone’s browser. Its fixed bottom bar has tabs for Home, Providers, Activity, Tools and Connect. Tap the provider filter to choose the tools you use. Then switch to Activity to see what changed for those providers.

<table>
  <tr>
    <th scope="col">Choose your providers</th>
    <th scope="col">Follow them in Activity</th>
  </tr>
  <tr>
    <td valign="top"><a href="https://headroomai.dev/"><img src="docs/img/tour-mobile-filter.png" width="290" alt="Mobile provider picker with Claude and Gemini selected"></a></td>
    <td valign="top"><a href="https://headroomai.dev/activity?v=claude,gemini"><img src="docs/img/tour-mobile-activity.png" width="290" alt="Activity for Claude and Gemini with the persistent bottom navigation"></a></td>
  </tr>
</table>

## Connect alerts and feeds

### Telegram reset alerts

Open [@headroomaibot](https://t.me/headroomaibot) for alerts in a direct message or group. Pick providers and choose which updates you want, including resets, changes to limits and new models. The example below is an actual banked-reset alert from the [public Headroom channel](https://t.me/headroomai/128), with the original announcement linked.

[![Public Telegram alert for a Codex banked reset, with its scope and source](docs/img/tour-telegram.png)](https://t.me/headroomai/128)

### RSS, Atom and team chat

Use [Connect](https://headroomai.dev/connect#feeds) to choose all events, a single provider or a topic such as resets, limit changes or model news. Switch between Atom and RSS, preview recent entries and copy the URL. Connect includes setup recipes for Slack, Teams, Discord, Matrix, Zapier, n8n, IFTTT and Home Assistant.

[![Feed builder with Claude and Atom selected, a copyable URL and recent feed entries](docs/img/tour-feeds.png)](https://headroomai.dev/connect#feeds)

Use the [Claude Atom feed](https://headroomai.dev/feeds/claude.atom) in a reader or subscribe to it from Slack with its RSS app. The [reset RSS feed](https://headroomai.dev/feeds/resets.rss) covers resets across providers. For a small status display, add a [Shields.io reset badge](docs/badges.md).

## Use the data

The read-only [AI usage-limits API](https://headroomai.dev/connect#api) works without an API key. The snapshot assembles the data behind the homepage in a single response. Separate endpoints let you pull current status, reset history, limit changes or recent model and release news for your own dashboard or automation.

| What you want | Endpoint |
| --- | --- |
| A dashboard snapshot | [`/api/v1/snapshot`](https://headroomai.dev/api/v1/snapshot) |
| Eight providers and their supported event categories | [`/api/v1/vendors`](https://headroomai.dev/api/v1/vendors) |
| Latest and recent resets, timing statistics and freshness | [`/api/v1/status`](https://headroomai.dev/api/v1/status) |
| Source-linked histories of resets and limit changes | [`/api/v1/resets`](https://headroomai.dev/api/v1/resets) · [`/api/v1/limits`](https://headroomai.dev/api/v1/limits) |
| Model launches, releases and announcements | [`/api/v1/news`](https://headroomai.dev/api/v1/news) |

This example uses curl and jq to fetch status and select Claude.

```sh
curl -fsS https://headroomai.dev/api/v1/status |
  jq '.data[] | select(.vendor == "claude") |
      {vendor, last_reset: (.last_reset | {at, class}), freshness: .freshness.state}'
```

The example returned these fields on December 10, Pacific time.

```json
{
  "vendor": "claude",
  "last_reset": {"at": "2026-11-10T21:59:58.000Z", "class": "banked"},
  "freshness": "fresh"
}
```

Status responses carry an `ETag`. Send it as `If-None-Match` on a later request to get HTTP `304` when the data is unchanged. Poll at most once every five minutes. The [API reference](docs/api.md) covers field shapes, caching, errors and versioning. [OpenAPI 3.1](https://headroomai.dev/api/v1/openapi.json) · [llms.txt](https://headroomai.dev/llms.txt)

The repository contains the [public exports](data/), API and badge documentation and the export script. Download reset and limit-change histories in JSON or CSV, or recent model launches in JSON. Headroom covers Claude, Codex, Gemini, Grok, Kimi, GLM, Qwen and Muse Code.

## How to read the records

Headroom counts announced resets, excludes duplicates and future scheduled events, and links each entry to its available source. The timestamp in `at` can reflect when an announcement was published. [Method](https://headroomai.dev/about) · [Glossary](https://headroomai.dev/glossary) · [Data dictionary](data/README.md)

### Open data

Headroom’s own contributions to the data are licensed under [CC BY 4.0](LICENSE-DATA). Source-supplied material retains its sources’ terms. Code in `scripts/` and `.github/` is licensed under [MIT](LICENSE-CODE). Use this credit when reusing the data:

```text
Compiled by Headroom (https://headroomai.dev) from public announcements and other linked sources.
```

For corrections, [open an issue](https://github.com/mostly-working/headroomai/issues) with the record and its source. [Contributing](CONTRIBUTING.md) · [Privacy](https://headroomai.dev/privacy)

## Not affiliated

Headroom is an independent project. It is not affiliated with, endorsed by or sponsored by Anthropic, OpenAI, Google, xAI, Moonshot AI, Z.ai, Alibaba Cloud, Meta or Telegram. Names are trademarks of their owners and are used only to say which product a record is about. Reset records describe observed public announcements, not official statements by any vendor; check your account for your current limits. The data is provided as is, without warranty of any kind.
