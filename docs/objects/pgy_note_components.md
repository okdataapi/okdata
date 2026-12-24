# PgyNoteComponents

> The components a brand put on a Xiaohongshu note through PGY: the search word in the text, the card in the comment area and the one at the end, with their text, button, link and brand.

Canonical page: https://okdata.online/docs/objects/pgy_note_components/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `note_id` | string | The note ID. |
| `url` | string | The note on xiaohongshu.com. |
| `content` | PgyNoteComponent \| null | The component in the note's text; null when it has none. |
| `comment_area` | PgyNoteComponent \| null | The component at the top of the comments; null when it has none. |
| `note_bottom` | PgyNoteComponent \| null | The component at the end of the note; null when it has none (most notes). |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### PgyNoteComponent

| Field | Type | Description |
|---|---|---|
| `type` | string \| null | The platform's own name for the component type, e.g. NOTE_CONTENT_SEARCH (a search word in the text) or NOTE_COMMENT_SEARCH (a search card in the comments). |
| `name` | string \| null | The name the brand gave the component. |
| `search_word` | string \| null | The search the component opens; null when it is not a search component. |
| `text` | string \| null | The line the component shows. |
| `button_text` | string \| null | The component's button label. |
| `link` | string \| null | Where tapping it leads, as a link inside the Xiaohongshu app (xhsdiscover://…). |
| `brand_id` | string \| null | The brand's Xiaohongshu account ID; null when the component names no brand. |
| `brand_name` | string \| null | The brand's account name. |

## Endpoints that return a PgyNoteComponents

- [Xiaohongshu PGY note components](https://okdata.online/apis/xiaohongshu/pgy/notes/components/get/) (`xiaohongshu.get.pgy_note_components`): $0.045 per call
