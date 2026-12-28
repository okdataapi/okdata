# 红果短剧单集点赞评论数 API

> 红果短剧某一集的准确点赞数和评论数，可查第 1 到第 5 集（平台网页公开的集数）。红果不公开单集播放量。ext 里有短剧 ID 和集数。

网页版：https://okdata.online/zh/apis/hongguo/episodes/metrics/

- **接口**：`GET /v1/hongguo/metrics/episode`
- **ID**：`hongguo.metrics.episode`
- **价格**：$0.0035/次
- **返回**：一个 Post 对象（`data.item`）
- **状态**：预览
- **适合**：竞品监控、内容调研

## 价格

每次调用 $0.0035，返回一个结果。查 1,000 次共 $3.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 短剧 ID：红果短剧各列表里的 id，或 hongguoduanju.com/detail?series_id=<id> 里那串数字。（例：`7714345386122431512`） |
| `episode` | string: 1 / 2 / 3 / 4 / 5 | 否 | `1` | 第几集，1（默认）到 5。 |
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
curl -G "https://api.okdata.online/v1/hongguo/metrics/episode" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=7714345386122431512'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/hongguo/metrics/episode",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "7714345386122431512"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["id"], row["metrics"]["likes"], row["text"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/hongguo/metrics/episode');
url.searchParams.set('id', "7714345386122431512");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.id, row.metrics.likes, row.text.slice(0, 60));
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "hongguo.metrics.episode",
    "id": "7714345386122431512"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「红果短剧单集点赞评论数」找出点赞最多的五条内容，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "v1_96uiIFz6Uz4Xhz2WpMC9fjzKOEg",
      "url": "https://hongguoduanju.com/player/7714345386122431512",
      "type": "video",
      "title": null,
      "text": "",
      "lang": "zh",
      "published_at": "2026-11-02T09:30:00Z",
      "author": {
        "id": "MS4wLjABAAAAx7",
        "username": null,
        "name": "轻装徒步",
        "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
        "followers": 182300,
        "verified": true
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
      "hashtags": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "hongguo.metrics.episode",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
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

### 红果短剧单集点赞评论数接口多少钱？

每次调用 $0.0035，返回一个结果。查 1,000 次共 $3.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要红果短剧账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是红果短剧上的公开数据，不会用到你自己的红果短剧账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 红果短剧不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 红果短剧的其他接口

- [红果短剧全站剧目清单](https://okdata.online/zh/apis/hongguo/series/list/)：$0.016/次 · 每页约 500 条结果
- [红果短剧按题材列剧](https://okdata.online/zh/apis/hongguo/categories/series/list/)：$0.016/次 · 每页约 24 条结果
- [红果短剧上线日历](https://okdata.online/zh/apis/hongguo/releases/list/)：$0.016/次 · 每页约 100 条结果
- [红果短剧剧评](https://okdata.online/zh/apis/hongguo/series/reviews/list/)：$0.016/次 · 每页约 20 条评价
- [红果短剧单集评论](https://okdata.online/zh/apis/hongguo/episodes/comments/list/)：$0.016/次 · 每页约 20 条评论
- [红果短剧相关推荐](https://okdata.online/zh/apis/hongguo/series/related/list/)：$0.016/次 · 每页约 16 条结果
- [红果短剧全部季](https://okdata.online/zh/apis/hongguo/series/seasons/list/)：$0.06/次 · 每页约 10 条结果
- [红果短剧搜索](https://okdata.online/zh/apis/hongguo/series/search/)：$0.06/次 · 每页约 10 条结果
- [红果社区推荐](https://okdata.online/zh/apis/hongguo/community/posts/list/)：$0.06/次 · 每页约 10 条帖子
- [红果社区帖子详情](https://okdata.online/zh/apis/hongguo/community/posts/get/)：$0.035/次
- [红果社区帖子评论](https://okdata.online/zh/apis/hongguo/community/posts/comments/list/)：$0.035/次 · 每页约 10 条评论
- [红果社区评论回复](https://okdata.online/zh/apis/hongguo/community/comments/replies/list/)：$0.035/次 · 每页约 10 条评论
- [红果短剧评论回复](https://okdata.online/zh/apis/hongguo/comments/replies/list/)：$0.016/次 · 每页约 20 条评论
- [红果短剧演员作品](https://okdata.online/zh/apis/hongguo/performers/series/list/)：$0.016/次 · 每页约 70 条结果
- [红果短剧榜单](https://okdata.online/zh/apis/hongguo/series/trending/)：$0.016/次 · 每页约 20 条结果
- [红果短剧详情](https://okdata.online/zh/apis/hongguo/series/get/)：$0.0035/次
- [红果短剧搜索联想词](https://okdata.online/zh/apis/hongguo/keywords/related/)：$0.0035/次 · 每页约 10 条结果
