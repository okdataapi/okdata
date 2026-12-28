# B站分区视频 API

> B站某个子分区在一段日期内发布的视频，每页 50 个：不填 since 或 until 时为最近 7 天，可按播放最多（默认）、最新、收藏、弹幕或评论最多排。每个带标题、简介、UP 主、时长、播放、评论、弹幕和收藏数；ext 里有在列表中的名次和该分区的视频总数。不含点赞数。某页不满 50 个不代表到底。

网页版：https://okdata.online/zh/apis/bilibili/categories/videos/list/

- **接口**：`GET /v1/bilibili/list/category_videos`
- **ID**：`bilibili.list.category_videos`
- **价格**：$0.028/次 · 每页约 50 条视频
- **返回**：一页约 50 条视频（`data.items`，Post 对象）
- **状态**：预览
- **适合**：内容调研、热点研究

## 价格

每次调用 $0.028，返回一页，约 50 条视频。抓 1,000 条视频大约要 20 次调用，合计 $0.56。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `category` | string | 是 |  | 子分区编号，如 17 单机游戏、172 手机游戏、21 日常、138 搞笑、201 科学科普、207 财经商业、95 数码、231 计算机技术、27 综合动画、31 翻唱、193 MV、76 美食制作、157 美妆护肤、158 穿搭、164 健身、249 足球、235 篮球、176 汽车生活、218 喵星人、182 影视杂谈、254 亲子。不接受一级分区。（例：`17`） |
| `sort` | string: most_viewed / newest / most_favorited / most_danmaku / most_commented | 否 | `most_viewed` | most_viewed 播放最多（默认）、newest 最新、most_favorited 收藏最多、most_danmaku 弹幕最多、most_commented 评论最多。 |
| `since` | string | 否 |  | 最早发布日期，YYYY-MM-DD（北京时间），含当天；只填 since 时截至今天。since 和 until 最多相隔 90 天。（例：`2026-12-18`） |
| `until` | string | 否 |  | 最晚发布日期，YYYY-MM-DD（北京时间），含当天；只填 until 时从它往前 6 天开始。（例：`2026-12-24`） |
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
curl -G "https://api.okdata.online/v1/bilibili/list/category_videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'category=17'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/bilibili/list/category_videos",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"category": "17"},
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
const url = new URL('https://api.okdata.online/v1/bilibili/list/category_videos');
url.searchParams.set('category', "17");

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
    "capability": "bilibili.list.category_videos",
    "category": "17"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「B站分区视频」找出点赞最多的五条内容，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "BV1Gx4y1H7kQ",
        "url": "https://www.bilibili.com/video/BV1Gx4y1H7kQ",
        "type": "video",
        "title": "用 Claude Code 半小时做完一个爬虫面板",
        "text": "从零开始，全程不写一行 CSS。",
        "lang": "zh",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "3546581234567890",
          "username": null,
          "name": "周末写代码",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 88100,
          "verified": true
        },
        "metrics": {
          "views": 1250000,
          "likes": 48200,
          "comments": 1312,
          "shares": 2210,
          "favorites": 9650,
          "reposts": null
        },
        "images": null,
        "hashtags": [
          "编程",
          "AI"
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
    "capability": "bilibili.list.category_videos",
    "result_status": "complete",
    "billing": {
      "amount": "0.028",
      "currency": "USD",
      "balance_after": "9.972"
    },
    "unavailable": {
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

### B站分区视频接口多少钱？

每次调用 $0.028，返回一页，约 50 条视频。抓 1,000 条视频大约要 20 次调用，合计 $0.56。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.028 的调用。

### 需要B站账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是B站上的公开数据，不会用到你自己的B站账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### B站不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## B站的其他接口

- [B站视频搜索](https://okdata.online/zh/apis/bilibili/videos/search/)：$0.0025/次 · 每页约 20 条视频
- [B站视频详情](https://okdata.online/zh/apis/bilibili/videos/get/)：$0.0025/次
- [B站视频评论](https://okdata.online/zh/apis/bilibili/videos/comments/list/)：$0.0025/次 · 每页约 20 条评论
- [B站动态详情](https://okdata.online/zh/apis/bilibili/dynamics/get/)：$0.0025/次
- [B站动态评论](https://okdata.online/zh/apis/bilibili/dynamics/comments/list/)：$0.0035/次 · 每页约 20 条评论
- [B站热搜榜](https://okdata.online/zh/apis/bilibili/trends/list/)：$0.0025/次 · 每页约 50 条榜单
- [B站用户资料](https://okdata.online/zh/apis/bilibili/users/get/)：$0.0025/次
- [B站用户投稿](https://okdata.online/zh/apis/bilibili/users/videos/list/)：$0.0025/次 · 每页约 30 条视频
- [B站评论回复](https://okdata.online/zh/apis/bilibili/comments/replies/list/)：$0.0025/次 · 每页约 20 条评论
- [B站综合热门](https://okdata.online/zh/apis/bilibili/videos/trending/)：$0.0025/次 · 每页约 20 条视频
- [B 站花火 UP 主搜索](https://okdata.online/zh/apis/bilibili/huahuo/creators/search/)：$0.028/次 · 每页约 20 位达人
- [B 站花火 UP 主商业资料](https://okdata.online/zh/apis/bilibili/huahuo/creators/get/)：$0.016/次
- [B 站花火 UP 主粉丝趋势](https://okdata.online/zh/apis/bilibili/huahuo/creators/followers/history/)：$0.016/次
- [B 站花火相似 UP 主](https://okdata.online/zh/apis/bilibili/huahuo/creators/similar/)：$0.016/次 · 每页约 20 位达人
- [B 站花火 UP 主榜单](https://okdata.online/zh/apis/bilibili/huahuo/creators/rankings/)：$0.016/次 · 每页约 50 位达人
- [B站直播间信息](https://okdata.online/zh/apis/bilibili/live/rooms/get/)：$0.0025/次
- [B站用户开播状态](https://okdata.online/zh/apis/bilibili/live/users/get/)：$0.0025/次
- [B站弹幕](https://okdata.online/zh/apis/bilibili/videos/danmaku/list/)：$0.075/次
- [B站视频字幕](https://okdata.online/zh/apis/bilibili/videos/transcript/get/)：$0.005/次
- [B站视频语音转文字](https://okdata.online/zh/apis/bilibili/videos/asr/get/)：$0.06/次
- [B站用户搜索](https://okdata.online/zh/apis/bilibili/users/search/)：$0.0025/次 · 每页约 20 个账号
- [B站视频音频流地址](https://okdata.online/zh/apis/bilibili/videos/media/get/)：$0.005/次
- [B站相关推荐视频](https://okdata.online/zh/apis/bilibili/videos/related/list/)：$0.06/次 · 每页约 40 条帖子
- [B站每周必看](https://okdata.online/zh/apis/bilibili/videos/weekly/list/)：$0.06/次 · 每页约 50 条帖子
- [B站入站必刷](https://okdata.online/zh/apis/bilibili/videos/classics/list/)：$0.06/次 · 每页约 100 条帖子
- [B站 UP 主合集](https://okdata.online/zh/apis/bilibili/users/collections/list/)：$0.06/次 · 每页约 20 条结果
- [B站合集视频](https://okdata.online/zh/apis/bilibili/collections/videos/list/)：$0.06/次 · 每页约 30 条视频
- [B站动态评论回复](https://okdata.online/zh/apis/bilibili/dynamics/comments/replies/list/)：$0.035/次 · 每页约 20 条评论
- [B 站番剧和剧集详情](https://okdata.online/zh/apis/bilibili/bangumi/get/)：$0.0025/次
- [B 站番剧分集评论](https://okdata.online/zh/apis/bilibili/bangumi/comments/list/)：$0.0025/次 · 每页约 20 条评论
- [B 站 UP 主动态](https://okdata.online/zh/apis/bilibili/users/dynamics/list/)：$0.0025/次 · 每页约 12 条帖子
- [B 站游戏详情](https://okdata.online/zh/apis/bilibili/games/get/)：$0.0025/次
- [B 站游戏评分](https://okdata.online/zh/apis/bilibili/games/review_summary/get/)：$0.0025/次
- [B 站游戏评价](https://okdata.online/zh/apis/bilibili/games/reviews/list/)：$0.0025/次 · 每页约 10 条评价
- [B 站游戏评价的回复](https://okdata.online/zh/apis/bilibili/games/reviews/replies/list/)：$0.0025/次 · 每页约 10 条评论
- [B 站游戏搜索](https://okdata.online/zh/apis/bilibili/games/search/)：$0.0025/次 · 每页约 20 个商品
- [B 站游戏榜单](https://okdata.online/zh/apis/bilibili/games/trending/)：$0.0025/次 · 每页约 20 个商品
- [B 站花火 X火商品榜](https://okdata.online/zh/apis/bilibili/huahuo/products/trending/)：$0.016/次 · 每页约 90 个商品
- [B 站花火视频榜](https://okdata.online/zh/apis/bilibili/huahuo/videos/trending/)：$0.016/次 · 每页约 15 条视频
- [B 站游戏开测表](https://okdata.online/zh/apis/bilibili/games/tests/list/)：$0.0025/次 · 每页约 20 个商品
- [B 站相关游戏](https://okdata.online/zh/apis/bilibili/games/related/list/)：$0.0025/次 · 每页约 10 个商品
- [B 站游戏攻略搜索](https://okdata.online/zh/apis/bilibili/games/guides/search/)：$0.0025/次 · 每页约 20 条帖子
- [B 站首页推荐](https://okdata.online/zh/apis/bilibili/home/videos/list/)：$0.0025/次 · 每页约 8 条视频
- [B 站花火 X火种草榜](https://okdata.online/zh/apis/bilibili/huahuo/creators/seeding/trending/)：$0.016/次 · 每页约 50 位达人
- [B 站花火行业带货 UP 主榜](https://okdata.online/zh/apis/bilibili/huahuo/creators/commerce/trending/)：$0.016/次 · 每页约 50 位达人
- [B 站花火商品带货 UP 主](https://okdata.online/zh/apis/bilibili/huahuo/products/creators/list/)：$0.016/次 · 每页约 50 位达人
- [B 站花火 UP 主近期稿件](https://okdata.online/zh/apis/bilibili/huahuo/creators/videos/list/)：$0.016/次 · 每页约 10 条视频
- [B 站花火 UP 主稿件表现](https://okdata.online/zh/apis/bilibili/huahuo/creators/metrics/get/)：$0.016/次
- [B 站花火 UP 主稿件高光](https://okdata.online/zh/apis/bilibili/huahuo/creators/highlights/get/)：$0.016/次
- [B 站番剧点评](https://okdata.online/zh/apis/bilibili/bangumi/reviews/list/)：$0.005/次 · 每页约 6 条评价
- [B 站番剧更新时间表](https://okdata.online/zh/apis/bilibili/bangumi/schedule/list/)：$0.095/次 · 每页约 50 条结果
- [B 站漫画榜](https://okdata.online/zh/apis/bilibili/manga/trending/)：$0.095/次 · 每页约 50 条结果
- [B 站话题动态](https://okdata.online/zh/apis/bilibili/topics/posts/list/)：$0.06/次 · 每页约 20 条帖子
- [B站排行榜](https://okdata.online/zh/apis/bilibili/videos/ranking/list/)：$0.016/次 · 每页约 100 条帖子
- [B站正在直播的直播间](https://okdata.online/zh/apis/bilibili/live/rooms/list/)：$0.028/次 · 每页约 30 条结果
- [B站话题搜索](https://okdata.online/zh/apis/bilibili/topics/search/)：$0.06/次 · 每页约 20 条结果
- [B站话题详情](https://okdata.online/zh/apis/bilibili/topics/get/)：$0.0025/次
- [B站搜索联想词](https://okdata.online/zh/apis/bilibili/keywords/related/)：$0.0025/次 · 每页约 10 条结果
- [B站会员购演出和展览](https://okdata.online/zh/apis/bilibili/events/list/)：$0.028/次 · 每页约 16 条结果
- [B站会员购活动场次和票档](https://okdata.online/zh/apis/bilibili/events/get/)：$0.0025/次
- [B 站番剧分集列表](https://okdata.online/zh/apis/bilibili/bangumi/episodes/list/)：$0.028/次 · 每页约 20 条帖子
- [B 站番剧影视片库](https://okdata.online/zh/apis/bilibili/bangumi/library/list/)：$0.045/次 · 每页约 20 条结果
- [B 站番剧影视热门榜](https://okdata.online/zh/apis/bilibili/bangumi/ranking/list/)：$0.095/次 · 每页约 100 条结果
- [B 站番剧全部点评](https://okdata.online/zh/apis/bilibili/bangumi/reviews/all/list/)：$0.022/次 · 每页约 20 条评价
