# YouTube 频道视频 API

> 按频道 ID 或用户名取频道的视频或 Shorts，从新到旧，每页约 30 条：标题、播放数、封面，普通视频还有时长和大约的发布时间。这些都是 YouTube 频道列表里显示的样子：播放数是取整的（“75K views”返回 75000，原文在 ext.views_text），时间是估算的（YouTube 只说“3 周前”）。要单个视频精确的播放数、点赞和发布时间，调用 youtube.videos.get。不存在的频道 ID 和没有这类视频的频道一样，返回空结果。

网页版：https://okdata.online/zh/apis/youtube/channels/videos/list/

- **接口**：`GET /v1/youtube/list/channel_videos`
- **ID**：`youtube.list.channel_videos`
- **价格**：$0.0025/次 · 每页约 30 条视频
- **返回**：一页约 30 条视频（`data.items`，Post 对象）
- **状态**：预览
- **适合**：竞品监控、内容调研

## 价格

每次调用 $0.0025，返回一页，约 30 条视频。抓 1,000 条视频大约要 34 次调用，合计 $0.085。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 否 |  | 频道 ID，UC 开头。id 和 username 二选一。（例：`UCLA_DiR1FfKNvjuUpBHmylQ`） |
| `username` | string | 否 |  | 频道的用户名（@ 后面那段），带不带 @ 都行。id 和 username 二选一。（例：`NASA`） |
| `type` | string: video / short | 否 | `video` | 普通视频（默认）或 Shorts。 |
| `sort` | string: latest | 否 | `latest` | 从新到旧；这个接口只有这一种顺序（没有按播放数排）。 |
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
curl -G "https://api.okdata.online/v1/youtube/list/channel_videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=UCLA_DiR1FfKNvjuUpBHmylQ'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/youtube/list/channel_videos",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "UCLA_DiR1FfKNvjuUpBHmylQ"},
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
const url = new URL('https://api.okdata.online/v1/youtube/list/channel_videos');
url.searchParams.set('id', "UCLA_DiR1FfKNvjuUpBHmylQ");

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
    "capability": "youtube.list.channel_videos",
    "id": "UCLA_DiR1FfKNvjuUpBHmylQ"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「YouTube 频道视频」找出点赞最多的五条内容，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "Zx3kP9vQm2A",
        "url": "https://www.youtube.com/watch?v=Zx3kP9vQm2A",
        "type": "video",
        "title": "Two nights, one backpack: my full camping kit",
        "text": "What I packed, what I would leave at home, and what it all weighs.",
        "lang": "en",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "UCa1b2c3d4e5f6g7h8i9j0kL",
          "username": "@trailkit",
          "name": "Trail Kit",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 412000,
          "verified": true
        },
        "metrics": {
          "views": 1250000,
          "likes": 48200,
          "comments": 1312,
          "shares": null,
          "favorites": null,
          "reposts": null
        },
        "images": null,
        "hashtags": [
          "camping"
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
    "capability": "youtube.list.channel_videos",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
    },
    "unavailable": {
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

### YouTube 频道视频接口多少钱？

每次调用 $0.0025，返回一页，约 30 条视频。抓 1,000 条视频大约要 34 次调用，合计 $0.085。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0025 的调用。

### 需要YouTube账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是YouTube上的公开数据，不会用到你自己的YouTube账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### YouTube不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## YouTube的其他接口

- [YouTube 视频搜索](https://okdata.online/zh/apis/youtube/videos/search/)：$0.005/次 · 每页约 20 条视频
- [YouTube 视频详情](https://okdata.online/zh/apis/youtube/videos/get/)：$0.005/次
- [YouTube 视频评论](https://okdata.online/zh/apis/youtube/videos/comments/list/)：$0.0025/次 · 每页约 20 条评论
- [YouTube 视频字幕](https://okdata.online/zh/apis/youtube/videos/transcript/get/)：$0.005/次
- [YouTube 评论回复](https://okdata.online/zh/apis/youtube/comments/replies/list/)：$0.0025/次 · 每页约 10 条评论
- [YouTube 频道帖子](https://okdata.online/zh/apis/youtube/channels/posts/list/)：$0.005/次 · 每页约 10 条帖子
- [YouTube 帖子详情](https://okdata.online/zh/apis/youtube/posts/get/)：$0.0025/次
- [YouTube 频道资料](https://okdata.online/zh/apis/youtube/channels/get/)：$0.005/次
- [YouTube 频道搜索](https://okdata.online/zh/apis/youtube/channels/search/)：$0.005/次 · 每页约 20 个账号
- [YouTube Shorts 搜索](https://okdata.online/zh/apis/youtube/shorts/search/)：$0.0025/次 · 每页约 50 条帖子
- [YouTube 频道播放列表](https://okdata.online/zh/apis/youtube/channels/playlists/list/)：$0.0025/次 · 每页约 30 条结果
- [YouTube 播放列表视频](https://okdata.online/zh/apis/youtube/playlists/videos/list/)：$0.0025/次 · 每页约 100 条视频
- [YouTube 相关视频](https://okdata.online/zh/apis/youtube/videos/related/list/)：$0.0025/次 · 每页约 20 条帖子
- [YouTube 搜索联想词](https://okdata.online/zh/apis/youtube/suggestions/list/)：$0.0025/次 · 每页约 14 条榜单
- [YouTube 频道直播](https://okdata.online/zh/apis/youtube/channels/lives/list/)：$0.0025/次 · 每页约 30 条帖子
- [YouTube 频道帖子评论](https://okdata.online/zh/apis/youtube/posts/comments/list/)：$0.0025/次 · 每页约 20 条评论
- [YouTube 频道帖子评论回复](https://okdata.online/zh/apis/youtube/posts/comments/replies/list/)：$0.0025/次 · 每页约 10 条评论
- [YouTube 推荐 Shorts](https://okdata.online/zh/apis/youtube/shorts/recommended/list/)：$0.0025/次 · 每页约 10 条帖子
- [YouTube 热门游戏](https://okdata.online/zh/apis/youtube/games/trending/)：$0.06/次 · 每页约 50 条榜单
- [YouTube 游戏正在直播](https://okdata.online/zh/apis/youtube/games/lives/list/)：$0.06/次 · 每页约 50 条结果
- [YouTube Music 排行榜](https://okdata.online/zh/apis/youtube/music/charts/list/)：$0.06/次 · 每页约 20 条结果
- [YouTube Music 新发行](https://okdata.online/zh/apis/youtube/music/releases/list/)：$0.06/次 · 每页约 50 条结果
- [YouTube 话题标签视频](https://okdata.online/zh/apis/youtube/hashtags/videos/list/)：$0.0025/次 · 每页约 36 条视频
- [YouTube 频道内搜索](https://okdata.online/zh/apis/youtube/channels/videos/search/)：$0.0025/次 · 每页约 30 条视频
- [YouTube 热门 Shorts](https://okdata.online/zh/apis/youtube/shorts/trending/)：$0.005/次 · 每页约 35 条帖子
