# Badges

Each vendor has a [Shields.io endpoint badge](https://shields.io/badges/endpoint-badge) showing the time of its last reset.

```sh
curl -s https://headroomai.dev/badge/claude.json
# {"schemaVersion":1,"label":"Claude reset","message":"Nov 10 · 19d ago","color":"000000","cacheSeconds":300}
```

The JSON follows Shields' endpoint schema. The endpoint is cached for 300 seconds; Shields adds its own cache. Webhooks are not offered.

## Markdown

The URL passed to Shields is the percent-encoded badge URL:

```markdown
![Claude reset](https://img.shields.io/endpoint?url=https%3A%2F%2Fheadroomai.dev%2Fbadge%2Fclaude.json)
```

| Vendor | `{id}` | Markdown |
| --- | --- | --- |
| Claude | `claude` | `![Claude reset](https://img.shields.io/endpoint?url=https%3A%2F%2Fheadroomai.dev%2Fbadge%2Fclaude.json)` |
| Codex | `codex` | `![Codex reset](https://img.shields.io/endpoint?url=https%3A%2F%2Fheadroomai.dev%2Fbadge%2Fcodex.json)` |
| Gemini | `gemini` | `![Gemini reset](https://img.shields.io/endpoint?url=https%3A%2F%2Fheadroomai.dev%2Fbadge%2Fgemini.json)` |
| Grok | `grok` | `![Grok reset](https://img.shields.io/endpoint?url=https%3A%2F%2Fheadroomai.dev%2Fbadge%2Fgrok.json)` |
| Kimi | `kimi` | `![Kimi reset](https://img.shields.io/endpoint?url=https%3A%2F%2Fheadroomai.dev%2Fbadge%2Fkimi.json)` |
| GLM | `glm` | `![GLM reset](https://img.shields.io/endpoint?url=https%3A%2F%2Fheadroomai.dev%2Fbadge%2Fglm.json)` |
| Qwen | `qwen` | `![Qwen reset](https://img.shields.io/endpoint?url=https%3A%2F%2Fheadroomai.dev%2Fbadge%2Fqwen.json)` |
| Muse Code | `musecode` | `![Muse Code reset](https://img.shields.io/endpoint?url=https%3A%2F%2Fheadroomai.dev%2Fbadge%2Fmusecode.json)` |

Please link the badge to <https://headroomai.dev> if you can.
