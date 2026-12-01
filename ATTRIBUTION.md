# Attribution

## Credit line to copy

The same line as in the [README](README.md#open-data):

```text
Compiled by Headroom (https://headroomai.dev) from the public trackers listed at https://headroomai.dev/about and official vendor posts. Includes data from claude-resets.com, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), filtered and merged by Headroom. Data from SI Resets (https://si-resets.com). Data from Claude Code Resets (https://claude-reset.com).
```

When you reuse the data, keep the credit to Headroom and to the source trackers, link the licence, and say if you changed the data.

Headroom's own contributions are licensed under CC BY 4.0. Records from claude-resets.com are licensed under CC BY 4.0 by claude-resets.com. Records from other trackers and vendor posts retain their sources' terms. See [LICENSE-DATA](LICENSE-DATA).

The `attribution` field in the JSON files and in `data/metadata.json` is copied from the API as it was at export time. It is not the line to copy; the line above is.

## Sources

Headroom filters and merges records from these public trackers. Headroom credits the trackers and links to their sites.

- [claude-resets.com](https://claude-resets.com) supplies Claude and Codex records (`S3`). Its catalog is licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit claude-resets.com when you reuse those records.
- [Claude Code Resets](https://claude-reset.com) supplies Claude records. Its [API documentation](https://claude-reset.com/api/docs) asks users to credit it with the wording “Data from Claude Code Resets” and link the tracker name to its home page. No licence published.
- [codex-resets.com](https://codex-resets.com): Codex. No licence for its data published.
- [gemini-resets.com](https://gemini-resets.com): Gemini, with [agyresets.com](https://agyresets.com) as a fallback. No licence published.
- [grok.si-resets.com](https://grok.si-resets.com), [kimi-resets.com](https://kimi-resets.com), [glm-resets.com](https://glm-resets.com), [qwen-resets.com](https://qwen-resets.com) and [musecode-resets.com](https://musecode-resets.com): Grok, Kimi, GLM, Qwen and Muse Code. No licence published.
- Data from [SI Resets](https://si-resets.com).

"No licence published" reflects a check of each tracker on 2026-11-30.

Vendor sources:

- OpenAI news, Anthropic release notes and GitHub releases, for news and releases.
- For new models: the Google AI Studio changelog, the xAI and Z.ai release notes, and the Alibaba Cloud Model Studio and Meta model pages.

The current list is on <https://headroomai.dev/about>.

## Post texts

The texts of posts and announcements are not included in this dataset. Each record links to the original post in `url`; the text there belongs to its author. The `author` field holds the public account that posted the announcement (the X handle for posts on X, otherwise the publisher's name). Model titles in `models.json` are Headroom's own (`<model name> is out`); vendor headlines are left out (`title` is `null`).
