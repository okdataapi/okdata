# Product Hunt 周榜、月榜和年榜 API

> Product Hunt 排行榜上某一周（默认）、某月或某年的前 50 名新品，可取当期，也可取 2026 年以来的往期：名次（ext.rank，并列的名次相同）、名称、一句话介绍、链接、官网链接（ext.website）、图片、点赞数（metrics.likes）和评论数（统计时刻见 ext.counted_at，所以名次不一定按点赞数排）、发布时间，以及周期名称（ext.period_label）。producthunt.products.trending 给的是最近 1、7 或 30 天的新品，不含点赞、评论和图片；这里是 Product Hunt 按自然周、月、年出的官方榜单。不提供制作者和点赞者。

网页版：https://okdata.online/zh/apis/producthunt/leaderboard/list/

- **接口**：`GET /v1/producthunt/list/leaderboard`
- **ID**：`producthunt.list.leaderboard`
- **价格**：$0.06/次 · 每页约 50 条帖子
- **返回**：一页约 50 条帖子（`data.items`，Post 对象）
- **状态**：预览
- **适合**：热点研究、选品定价

## 价格

每次调用 $0.06，返回一页，约 50 条帖子。抓 1,000 条帖子大约要 20 次调用，合计 $1.20。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `period` | string: weekly / monthly / yearly | 否 |  | 哪个榜：weekly 周榜、monthly 月榜或 yearly 年榜。不填时按 date 的写法定（2026-11 为月榜、2026 为年榜），否则为周榜。 |
| `date` | string | 否 |  | 要看的周期里的任意一天（YYYY-MM-DD），或直接写周期：周 2026-W51、月 2026-11、年 2026。从 2026 年起；不填为当前周期。（例：`2026-12-21`） |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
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
curl "https://api.okdata.online/v1/producthunt/list/leaderboard" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/producthunt/list/leaderboard",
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
const url = new URL('https://api.okdata.online/v1/producthunt/list/leaderboard');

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
    "capability": "producthunt.list.leaderboard"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Product Hunt 周榜、月榜和年榜」找出点赞最多的五条内容，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "trailkit",
        "url": "https://www.producthunt.com/products/trailkit",
        "type": "text",
        "title": "Trail Kit",
        "text": "Plan a two-night hike and pack the lightest kit",
        "lang": "en",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "",
          "username": null,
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
        "hashtags": null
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
    "capability": "producthunt.list.leaderboard",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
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

### Product Hunt 周榜、月榜和年榜接口多少钱？

每次调用 $0.06，返回一页，约 50 条帖子。抓 1,000 条帖子大约要 20 次调用，合计 $1.20。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.06 的调用。

### 需要Product Hunt账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Product Hunt上的公开数据，不会用到你自己的Product Hunt账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Product Hunt不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Product Hunt的其他接口

- [Product Hunt 热门新品](https://okdata.online/zh/apis/producthunt/products/trending/)：$0.0035/次 · 每页约 20 个商品
- [Product Hunt 产品详情](https://okdata.online/zh/apis/producthunt/products/get/)：$0.007/次
- [Product Hunt 产品评价](https://okdata.online/zh/apis/producthunt/products/reviews/list/)：$0.0035/次 · 每页约 20 条评价
- [Product Hunt 分类新品](https://okdata.online/zh/apis/producthunt/categories/products/list/)：$0.06/次 · 每页约 50 个商品
