# Snippet

> A short piece of text with its headline, where it comes from and the day it is for: a line of a news brief, a hot comment.

Canonical page: https://okdata.online/docs/objects/snippet/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `rank` | integer \| null | Position in the list, from 1; null for a single text. |
| `title` | string \| null | The headline, where the text has one. |
| `text` | string | The text. |
| `source` | string \| null | Where the text comes from, in the source's words: the song a comment is under. |
| `date` | string \| null | The day the text is for, YYYY-MM-DD, where given. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a Snippet

- [Daily news brief](https://okdata.online/apis/news/briefs/list/) (`news.list.daily_briefs`): $0.0025 per call · about 40 results per page
- [Random NetEase Cloud Music hot comment](https://okdata.online/apis/netease_music/hot_comments/random/) (`netease_music.get.random_hot_comment`): $0.0025 per call
- [Zhuanzhuan model inspection records](https://okdata.online/apis/zhuanzhuan/models/inspections/list/) (`zhuanzhuan.list.model_inspections`): $0.06 per call · about 40 results per page
- [Zhuanzhuan faults that lower trade-in prices](https://okdata.online/apis/zhuanzhuan/trade_in/defects/list/) (`zhuanzhuan.list.trade_in_defects`): $0.06 per call · about 8 results per page
- [NetEase Cloud Music song facts](https://okdata.online/apis/netease_music/songs/facts/list/) (`netease_music.list.song_facts`): $0.035 per call · about 12 results per page
