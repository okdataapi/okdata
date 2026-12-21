# TextCheck

> 一段文案的违禁词检测结果：国内平台在帖子和广告里禁用或会限流审核的词，分禁用词和敏感词。

网页版：https://okdata.online/zh/docs/objects/text_check/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `text` | string | 送检的原文。 |
| `flagged` | boolean | 有任何禁用词或敏感词时为 true。 |
| `banned_words` | string[] | 平台明令禁用的词，按出现顺序。 |
| `sensitive_words` | string[] | 平台可能限流或审核的词，按出现顺序。 |
| `categories` | string[] | 检出的词类，中文原样（禁用词、敏感词）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 TextCheck 的接口

- [文案违禁词检测](https://okdata.online/zh/apis/all/texts/check/) (`all.texts.check`): $0.028/次
