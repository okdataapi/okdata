# 微博按时间段搜索 API

> 按关键词搜某两天之间（北京时间）发的微博，从新到旧，每页约 10 条：正文、作者、所转发的原微博、图片和精确到分钟的发布时间。可以查到实时搜索翻不到的较早内容。

网页版：https://okdata.online/zh/apis/weibo/posts/timerange/search/

- **接口**：`GET /v1/weibo/search/post_timerange`
- **ID**：`weibo.search.post_timerange`
- **价格**：$0.0025/次 · 每页约 10 条帖子
- **返回**：一页约 10 条帖子（`data.items`，Post 对象）
- **状态**：预览
- **适合**：口碑分析、热点研究

## 价格

每次调用 $0.0025，返回一页，约 10 条帖子。抓 1,000 条帖子大约要 100 次调用，合计 $0.25。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 关键词，和在平台搜索框里输入的一样。（例：`新能源`） |
| `since` | string | 是 |  | 开始日期，YYYY-MM-DD，北京时间。（例：`2026-11-28`） |
| `until` | string | 是 |  | 结束日期，YYYY-MM-DD，北京时间（含当天）。（例：`2026-11-29`） |
| `only` | string: original / verified | 否 |  | 只要原创（不含转发），或只要认证用户发的。 |
| `media` | string: image / video | 否 |  | 只要带图片的，或只要带视频的。 |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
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
curl -G "https://api.okdata.online/v1/weibo/search/post_timerange" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=新能源' \
  --data-urlencode 'since=2026-11-28' \
  --data-urlencode 'until=2026-11-29'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/weibo/search/post_timerange",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "新能源", "since": "2026-11-28", "until": "2026-11-29"},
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
const url = new URL('https://api.okdata.online/v1/weibo/search/post_timerange');
url.searchParams.set('query', "新能源");
url.searchParams.set('since', "2026-11-28");
url.searchParams.set('until', "2026-11-29");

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
    "capability": "weibo.search.post_timerange",
    "query": "新能源",
    "since": "2026-11-28",
    "until": "2026-11-29"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「微博按时间段搜索」找出点赞最多的五条内容，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "5098765432109876",
        "url": "https://weibo.com/1234567890/PbQ7rT2xZ",
        "type": "text",
        "title": null,
        "text": "新品今天开售，评论区抽三位送同款。",
        "lang": "zh",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "1234567890",
          "username": null,
          "name": "轻装户外官方",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 532000,
          "verified": true
        },
        "metrics": {
          "views": null,
          "likes": 48200,
          "comments": 1312,
          "shares": null,
          "favorites": null,
          "reposts": 640
        },
        "images": [
          "https://wx1.sinaimg.example.com/large/abc123.jpg"
        ],
        "hashtags": [
          "新品发布"
        ]
      }
    ]
  },
  "page": {
    "next_cursor": "c1.k3Vq9TzR0bYw2LmXe8NdPa",
    "cursor_expires_at": "2026-11-12T08:00:00Z",
    "has_more": true,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "weibo.search.post_timerange",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
    },
    "unavailable": {
      "metrics.views": "platform",
      "metrics.shares": "platform",
      "metrics.favorites": "platform"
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

### 微博按时间段搜索接口多少钱？

每次调用 $0.0025，返回一页，约 10 条帖子。抓 1,000 条帖子大约要 100 次调用，合计 $0.25。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0025 的调用。

### 需要微博账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是微博上的公开数据，不会用到你自己的微博账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 微博不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 微博的其他接口

- [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/)：$0.0025/次 · 每页约 10 条帖子
- [微博热搜](https://okdata.online/zh/apis/weibo/trends/list/)：$0.0025/次 · 每页约 50 条榜单
- [微博账号信息](https://okdata.online/zh/apis/weibo/users/get/)：$0.0025/次
- [微博详情](https://okdata.online/zh/apis/weibo/posts/get/)：$0.0025/次
- [微博评论](https://okdata.online/zh/apis/weibo/posts/comments/list/)：$0.0025/次 · 每页约 20 条评论
- [微博评论回复](https://okdata.online/zh/apis/weibo/comments/replies/list/)：$0.0025/次 · 每页约 20 条评论
- [微博用户微博](https://okdata.online/zh/apis/weibo/users/posts/list/)：$0.0025/次 · 每页约 20 条帖子
- [微博用户搜索](https://okdata.online/zh/apis/weibo/users/search/)：$0.0025/次 · 每页约 20 个账号
- [微博用户视频](https://okdata.online/zh/apis/weibo/users/videos/list/)：$0.0025/次 · 每页约 20 条视频
- [微博视频转文字](https://okdata.online/zh/apis/weibo/videos/transcript/get/)：$0.06/次
- [微博话题搜索](https://okdata.online/zh/apis/weibo/topics/search/)：$0.0025/次 · 每页约 20 条结果
- [微博转发列表](https://okdata.online/zh/apis/weibo/posts/reposts/list/)：$0.0025/次 · 每页约 20 条帖子
- [微博视频/图片文件地址](https://okdata.online/zh/apis/weibo/posts/media/get/)：$0.0025/次
- [微博分类热榜](https://okdata.online/zh/apis/weibo/hotspots/list/)：$0.0025/次 · 每页约 50 条榜单
- [微博智搜回答](https://okdata.online/zh/apis/weibo/ai_answers/get/)：$0.0025/次
- [微博账号内搜索](https://okdata.online/zh/apis/weibo/users/posts/search/)：$0.0025/次 · 每页约 48 条帖子
- [微博热门榜](https://okdata.online/zh/apis/weibo/posts/trending/)：$0.0025/次 · 每页约 20 条帖子
- [微博用户文章](https://okdata.online/zh/apis/weibo/users/articles/list/)：$0.0025/次 · 每页约 10 篇文章
- [微博用户的视频合集](https://okdata.online/zh/apis/weibo/users/collections/list/)：$0.0025/次 · 每页约 20 条结果
- [微博合集里的视频](https://okdata.online/zh/apis/weibo/collections/videos/list/)：$0.0025/次 · 每页约 20 条视频
- [微博首页推荐](https://okdata.online/zh/apis/weibo/home/posts/list/)：$0.0025/次 · 每页约 10 条帖子
- [微博精选视频](https://okdata.online/zh/apis/weibo/videos/featured/list/)：$0.0025/次 · 每页约 10 条帖子
- [微博相似搜索词](https://okdata.online/zh/apis/weibo/keywords/related/)：$0.0025/次 · 每页约 50 条结果
- [微博图片搜索](https://okdata.online/zh/apis/weibo/images/search/)：$0.0025/次 · 每页约 20 条结果
- [微博用户相册](https://okdata.online/zh/apis/weibo/users/photos/list/)：$0.0025/次 · 每页约 20 条结果
- [微博视频搜索](https://okdata.online/zh/apis/weibo/videos/search/)：$0.0025/次 · 每页约 10 条视频
- [微博视频频道](https://okdata.online/zh/apis/weibo/videos/channels/list/)：$0.007/次 · 每页约 95 条结果
- [微博视频频道的视频](https://okdata.online/zh/apis/weibo/channels/videos/list/)：$0.0025/次 · 每页约 20 条视频
- [微博用户的音频](https://okdata.online/zh/apis/weibo/users/audios/list/)：$0.0025/次 · 每页约 20 条帖子
- [微博账号的超话](https://okdata.online/zh/apis/weibo/users/super_topic/get/)：$0.0025/次
- [微博正在直播的直播间](https://okdata.online/zh/apis/weibo/live/rooms/list/)：$0.06/次 · 每页约 50 条结果
- [微博直播间](https://okdata.online/zh/apis/weibo/live/rooms/get/)：$0.035/次
- [微博头条文章](https://okdata.online/zh/apis/weibo/articles/get/)：$0.035/次
- [微博今日热搜](https://okdata.online/zh/apis/weibo/trends/today/list/)：$0.0025/次 · 每页约 50 条榜单
- [微博单条热搜记录](https://okdata.online/zh/apis/weibo/trends/get/)：$0.035/次
- [微博每日热搜简报](https://okdata.online/zh/apis/weibo/trends/briefs/list/)：$0.0025/次 · 每页约 20 条结果
- [微博话题数据](https://okdata.online/zh/apis/weibo/topics/get/)：$0.035/次
- [微博话题走势](https://okdata.online/zh/apis/weibo/topics/history/)：$0.06/次
- [微博关键词声量](https://okdata.online/zh/apis/weibo/keywords/metrics/)：$0.035/次
- [微博关键词走势](https://okdata.online/zh/apis/weibo/keywords/history/)：$0.06/次
- [微博智搜指数](https://okdata.online/zh/apis/weibo/ai_search/index/history/)：$0.012/次
- [微博智搜相关问题](https://okdata.online/zh/apis/weibo/questions/related/)：$0.0025/次 · 每页约 3 条结果
