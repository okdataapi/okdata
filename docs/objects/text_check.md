# TextCheck

> A text checked for the words Chinese platforms ban or flag in posts and ads: the banned words, the sensitive words and their kinds.

Canonical page: https://okdata.online/docs/objects/text_check/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `text` | string | The text as sent. |
| `flagged` | boolean | True when it has any banned or sensitive word. |
| `banned_words` | string[] | Words platforms ban outright, in order of appearance. |
| `sensitive_words` | string[] | Words platforms may limit or review, in order of appearance. |
| `categories` | string[] | The kinds of word found, in Chinese, as the checker names them. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a TextCheck

- [Banned-word check for Chinese post copy](https://okdata.online/apis/all/texts/check/) (`all.texts.check`): $0.028 per call
