# Attribution

## Credit line to copy

The same line as in the [README](README.md#open-data):

```text
Compiled by Headroom (https://headroomai.dev) from public announcements and other linked sources.
```

When you reuse the data, keep the credit to Headroom, link the licence, and say if you changed the data.

Headroom's own contributions are licensed under CC BY 4.0. Records from vendor posts retain their sources' terms. See [LICENSE-DATA](LICENSE-DATA).

The `attribution` field in the JSON files and in `data/metadata.json` is copied from the API as it was at export time. It is not the line to copy; the line above is.

## Sources

Headroom compiles public announcements and plan information. A record’s URL identifies the available source. The site’s limit-change archive labels secondary sources, including press or forum reports.

Vendor sources:

- OpenAI news, Anthropic release notes and GitHub releases, for news and releases.
- For new models: the Google AI Studio changelog, the xAI and Z.ai release notes, and the Alibaba Cloud Model Studio and Meta model pages.

The current list is on <https://headroomai.dev/about>.

## Post texts

The texts of posts and announcements are omitted from the dataset. The `url` field points to the available source, which may reproduce the vendor's announcement. The `author` field identifies the account or organization credited with the announcement. Model titles in `models.json` use Headroom's own wording (`<model name> is out`). The export sets `title` to `null` when the title comes from the vendor.
