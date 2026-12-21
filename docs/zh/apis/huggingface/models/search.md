# Hugging Face 模型搜索 API

> 按关键词、发布者或任务搜公开模型，按下载量、点赞、热度或更新时间排，一次最多 20 个：模型 ID（owner/name）、名称、发布者、点赞数、标签和创建时间；ext 里有下载量、任务（pipeline tag）、框架、许可证、是否需申请、文件数和最近更新时间。

网页版：https://okdata.online/zh/apis/huggingface/models/search/

- **接口**：`GET /v1/huggingface/search/models`
- **ID**：`huggingface.search.models`
- **价格**：$0.016/次 · 每页约 20 条帖子
- **返回**：一页约 20 条帖子（`data.items`，Post 对象）
- **状态**：预览
- **适合**：热点研究、竞品监控

## 价格

每次调用 $0.016，返回一页，约 20 条帖子。抓 1,000 条帖子大约要 50 次调用，合计 $0.80。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 否 |  | 搜索词，如模型系列名或主题；不填列全站排名靠前的。（例：`qwen`） |
| `author` | string | 否 |  | 只要这个用户或组织发布的，如 deepseek-ai、openai。（例：`deepseek-ai`） |
| `task` | string | 否 |  | 只要这个任务的模型（Hugging Face 的 pipeline tag），如 text-generation、text-to-image。（例：`text-generation`） |
| `sort` | string: downloads / likes / trending / updated | 否 | `downloads` | 按下载量（默认）、点赞数、近期热度或最近更新排序。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Post](https://okdata.online/zh/docs/objects/post/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 内容在平台上的 ID。 |
| `url` | string | 内容链接。 |
| `type` | string | 内容类型。 |
| `title` | string \| null | 标题（视频、笔记、文章才有）。 |
| `text` | string | 文案、正文或简介，纯文本；文章为 Markdown。 |
| `lang` | string \| null | 语言代码，平台给出或检测得到。 |
| `published_at` | string \| null | 发布时间，ISO 8601，UTC；只有平台不给时间（wechat_mp.articles.metrics、wechat_channels.videos.metrics、youtube.channels.videos.list 取 Shorts 时）或某次回答里缺了时间（youtube.videos.get 偶尔会）时为 null，并列在 meta.unavailable 里。不会是空字符串。 |
| `author` | AccountRef | 发布者。 |
| `metrics` | Metrics | 抓取时的数据；平台不公开的为 null。 |
| `images` | string[] \| null | 图文内容的图片地址。 |
| `hashtags` | string[] \| null | 话题标签，不带 #。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl "https://api.okdata.online/v1/huggingface/search/models" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/huggingface/search/models",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["id"], row["metrics"]["likes"], row["text"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/huggingface/search/models');

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.id, row.metrics.likes, row.text.slice(0, 60));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "huggingface.search.models"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Hugging Face 模型搜索」找出点赞最多的五条内容，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "deepseek-ai/DeepSeek-R1",
        "url": "https://huggingface.co/deepseek-ai/DeepSeek-R1",
        "type": "text",
        "title": "DeepSeek-R1",
        "text": "",
        "lang": null,
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "deepseek-ai",
          "username": "deepseek-ai",
          "name": null,
          "avatar_url": null,
          "followers": null,
          "verified": null
        },
        "metrics": {
          "views": null,
          "likes": 48200,
          "comments": 1312,
          "shares": null,
          "favorites": null,
          "reposts": null
        },
        "images": null,
        "hashtags": [
          "transformers",
          "safetensors",
          "text-generation"
        ]
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "huggingface.search.models",
    "result_status": "complete",
    "billing": {
      "amount": "0.016",
      "currency": "USD",
      "balance_after": "9.984"
    },
    "unavailable": {
      "metrics.views": "platform",
      "metrics.shares": "platform",
      "metrics.favorites": "platform",
      "metrics.reposts": "platform"
    },
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## 错误

所有错误同一种结构：code、request_id、message 和 message_zh（每个 code 一句固定的话）、charged、retry、retry_after_seconds、param 和 docs_url，具体问题写在 problems 里。请求到了平台的调用出错（查不到、平台失败或超时）时，按这个接口的价格计一次费，charged 为 true，并给出 amount；参数错误这类还没请求到平台的错误不扣费。只有 settlement_unknown 的扣费结果要查询后才知道。完整列表：https://okdata.online/zh/docs/errors/

## 常见问题

### Hugging Face 模型搜索接口多少钱？

每次调用 $0.016，返回一页，约 20 条帖子。抓 1,000 条帖子大约要 50 次调用，合计 $0.80。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.016 的调用。

### 需要Hugging Face账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Hugging Face上的公开数据，不会用到你自己的Hugging Face账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Hugging Face不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Hugging Face的其他接口

- [Hugging Face 模型详情](https://okdata.online/zh/apis/huggingface/models/get/)：$0.0025/次
- [Hugging Face 数据集搜索](https://okdata.online/zh/apis/huggingface/datasets/search/)：$0.016/次 · 每页约 20 条帖子
- [Hugging Face 数据集详情](https://okdata.online/zh/apis/huggingface/datasets/get/)：$0.0025/次
- [Hugging Face Spaces 应用搜索](https://okdata.online/zh/apis/huggingface/spaces/search/)：$0.016/次 · 每页约 20 条帖子
- [Hugging Face 每日论文](https://okdata.online/zh/apis/huggingface/papers/daily/list/)：$0.06/次 · 每页约 20 条帖子
