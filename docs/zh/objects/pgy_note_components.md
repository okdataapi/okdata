# PgyNoteComponents

> 品牌通过蒲公英挂在一篇小红书笔记上的组件：正文里的搜索词、评论区的组件卡和笔记底部的组件，以及它们的文案、按钮、跳转和品牌。

网页版：https://okdata.online/zh/docs/objects/pgy_note_components/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `note_id` | string | 笔记 ID。 |
| `url` | string | 笔记在 xiaohongshu.com 的链接。 |
| `content` | PgyNoteComponent \| null | 正文里的组件；没有时为 null。 |
| `comment_area` | PgyNoteComponent \| null | 评论区顶部的组件；没有时为 null。 |
| `note_bottom` | PgyNoteComponent \| null | 笔记底部的组件；没有时为 null（大多数笔记没有）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### PgyNoteComponent

| 字段 | 类型 | 说明 |
|---|---|---|
| `type` | string \| null | 平台对组件类型的叫法，如 NOTE_CONTENT_SEARCH（正文搜索词）、NOTE_COMMENT_SEARCH（评论区搜索组件）。 |
| `name` | string \| null | 品牌给组件起的名字。 |
| `search_word` | string \| null | 组件打开的搜索词；不是搜索组件时为 null。 |
| `text` | string \| null | 组件上显示的文案。 |
| `button_text` | string \| null | 组件按钮上的文字。 |
| `link` | string \| null | 点击后的跳转，小红书 App 内的链接（xhsdiscover://…）。 |
| `brand_id` | string \| null | 品牌的小红书账号 ID；组件没有标品牌时为 null。 |
| `brand_name` | string \| null | 品牌账号名。 |

## 返回 PgyNoteComponents 的接口

- [小红书蒲公英笔记组件](https://okdata.online/zh/apis/xiaohongshu/pgy/notes/components/get/) (`xiaohongshu.get.pgy_note_components`): $0.045/次
