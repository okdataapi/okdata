# 抖音直播达人榜 API

> 星图发布的抖音直播达人榜，可选最新一期的日榜、周榜或月榜，每榜 100 位：按商品类目的带货榜（销售额和 GPM 区间、带货商品数）、娱乐和游戏主播的头部榜（场次、场均观看、互动率），以及涨粉最快的黑马榜（涨粉数）。每位带名次、昵称、头像、粉丝数和星图达人 ID（可传给 douyin.xingtu.creators.get）。

网页版：https://okdata.online/zh/apis/douyin/live/streamers/trending/

- **接口**：`GET /v1/douyin/live/streamers/trending`
- **ID**：`douyin.live.streamers.trending`
- **价格**：$0.007/次 · 每页约 100 条结果
- **返回**：一页约 100 条结果（`data.items`，LiveStreamer 对象）
- **状态**：预览
- **适合**：找博主、热点研究

## 价格

每次调用 $0.007，返回一页，约 100 条结果。抓 1,000 条结果大约要 10 次调用，合计 $0.07。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `board` | string: sales / top_entertainment / top_gaming / rising_entertainment / rising_gaming | 否 | `sales` | 哪个榜：按某个商品类目销售额排的带货榜（默认），按粉丝和播放排的娱乐或游戏主播头部榜，或直播涨粉最多的娱乐或游戏主播黑马榜。 |
| `period` | string: day / week / month | 否 | `day` | 最新一期的日榜、周榜或月榜（默认是前一天的日榜）。 |
| `category` | string: apparel / shoes / bags / beauty / personal_care / home / appliances / electronics / snacks / alcohol | 否 | `apparel` | board=sales 时的商品类目：服装、鞋靴、箱包、彩妆香水、个人护理、居家日用、电器、3C 数码及配件、休闲食品、酒类。其他榜不用填。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [LiveStreamer](https://okdata.online/zh/docs/objects/live_streamer/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 主播在榜单来源里的 ID：抖音是星图达人 ID（douyin.xingtu.creators.get 用它），TikTok 是用户 ID。 |
| `url` | string \| null | 主播主页（有的话）。 |
| `username` | string \| null | 用户名（榜单给的话）。 |
| `name` | string \| null | 昵称；平台不给时为 null。 |
| `avatar_url` | string \| null | 头像图片地址。 |
| `followers` | integer \| null | 粉丝数。 |
| `rank` | integer \| null | 在榜单上的名次，从 1 开始；不是榜单时为 null。 |
| `score` | number \| null | 榜单分数：TikTok 是积分，星图是 0 到 1 之间的分。 |
| `category` | string \| null | 内容或商品类目，平台原文。 |
| `room_id` | string \| null | 主播此刻所在的直播间 ID（榜单给的话）。 |
| `days` | integer \| null | 数据覆盖的天数；榜单没说时为 null。 |
| `sessions` | integer \| null | 期间的直播场次。 |
| `avg_views` | integer \| null | 平均每场的观看次数。 |
| `avg_unique_viewers` | integer \| null | 平均每场的观看人数。 |
| `avg_viewers` | integer \| null | 平均同时在线人数。 |
| `peak_viewers` | integer \| null | 最高同时在线人数。 |
| `avg_watch_seconds` | integer \| null | 观众平均停留秒数。 |
| `new_followers` | integer \| null | 期间直播涨粉数。 |
| `engagement_rate` | Band \| null | 互动率（平台的算法），0 到 1，区间。 |
| `gmv` | Band \| null | 期间的直播销售额（元），区间。 |
| `avg_gmv` | Band \| null | 平均每场的销售额（元），区间。 |
| `gpm` | Band \| null | 千次观看成交额（GPM，元），区间。 |
| `avg_price` | Band \| null | 所卖商品的平均价格（元），区间。 |
| `products` | integer \| null | 期间直播带过的商品数。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl "https://api.okdata.online/v1/douyin/live/streamers/trending" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/douyin/live/streamers/trending",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["rank"], row["name"], row["followers"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/douyin/live/streamers/trending');

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.rank, row.name, row.followers);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "douyin.live.streamers.trending"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「抖音直播达人榜」列出前十位主播，附粉丝数和数据。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "6835457055260672014",
        "url": "https://www.xingtu.cn/ad/creator/author-homepage/douyin-video/6835457055260672014",
        "username": null,
        "name": "轻装露营",
        "avatar_url": "https://cdn.example.com/avatar/1.jpg",
        "followers": 2457141,
        "rank": 1,
        "score": 0.95,
        "category": "服装",
        "room_id": null,
        "days": 1,
        "sessions": null,
        "avg_views": null,
        "avg_unique_viewers": null,
        "avg_viewers": null,
        "peak_viewers": null,
        "avg_watch_seconds": null,
        "new_followers": null,
        "engagement_rate": null,
        "gmv": {
          "min": 8000000,
          "max": 10000000
        },
        "avg_gmv": null,
        "gpm": {
          "min": 10000,
          "max": 100000
        },
        "avg_price": null,
        "products": 46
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
    "capability": "douyin.live.streamers.trending",
    "result_status": "complete",
    "billing": {
      "amount": "0.007",
      "currency": "USD",
      "balance_after": "9.993"
    },
    "unavailable": {},
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## 错误

所有错误同一种结构：code、request_id、message 和 message_zh（每个 code 一句固定的话）、charged、retry、retry_after_seconds、param 和 docs_url，具体问题写在 problems 里。请求到了平台的调用出错（查不到、平台失败或超时）时，按这个接口的价格计一次费，charged 为 true，并给出 amount；参数错误这类还没请求到平台的错误不扣费。只有 settlement_unknown 的扣费结果要查询后才知道。完整列表：https://okdata.online/zh/docs/errors/

## 常见问题

### 抖音直播达人榜接口多少钱？

每次调用 $0.007，返回一页，约 100 条结果。抓 1,000 条结果大约要 10 次调用，合计 $0.07。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.007 的调用。

### 需要抖音账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是抖音上的公开数据，不会用到你自己的抖音账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 抖音不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 抖音的其他接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/)：$0.022/次 · 每页约 7 条视频
- [抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/)：$0.0025/次
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/)：$0.0025/次 · 每页约 20 条评论
- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/)：$0.0025/次
- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/)：$0.0025/次 · 每页约 20 条视频
- [抖音热搜榜](https://okdata.online/zh/apis/douyin/trends/list/)：$0.0025/次 · 每页约 50 条榜单
- [抖音星图达人搜索](https://okdata.online/zh/apis/douyin/xingtu/creators/search/)：$0.005/次 · 每页约 20 位达人
- [抖音星图达人报价](https://okdata.online/zh/apis/douyin/xingtu/creators/rates/get/)：$0.045/次
- [抖音评论回复](https://okdata.online/zh/apis/douyin/comments/replies/list/)：$0.0025/次 · 每页约 20 条评论
- [抖音话题视频](https://okdata.online/zh/apis/douyin/hashtags/videos/list/)：$0.0025/次 · 每页约 10 条视频
- [抖音账号搜索](https://okdata.online/zh/apis/douyin/users/search/)：$0.0025/次 · 每页约 30 个账号
- [抖音视频播放量](https://okdata.online/zh/apis/douyin/videos/metrics/)：$0.0025/次
- [抖音相关视频](https://okdata.online/zh/apis/douyin/videos/related/)：$0.0025/次 · 每页约 10 条视频
- [抖音视频榜](https://okdata.online/zh/apis/douyin/videos/trending/)：$0.0025/次 · 每页约 9 条视频
- [抖音搜索框联想词](https://okdata.online/zh/apis/douyin/keywords/related/)：$0.022/次 · 每页约 10 条结果
- [抖音巨量算数品牌指数趋势](https://okdata.online/zh/apis/douyin/index/brands/history/)：$0.0025/次
- [抖音巨量算数品牌指数对比](https://okdata.online/zh/apis/douyin/index/brands/metrics/)：$0.0025/次
- [抖音巨量算数达人热门视频](https://okdata.online/zh/apis/douyin/index/creators/videos/list/)：$0.0025/次 · 每页约 20 条视频
- [抖音巨量算数达人粉丝画像](https://okdata.online/zh/apis/douyin/index/creators/audience/get/)：$0.0025/次
- [抖音巨量算数达人核心指标](https://okdata.online/zh/apis/douyin/index/creators/metrics/)：$0.0025/次
- [抖音巨量算数关键词人群画像](https://okdata.online/zh/apis/douyin/index/keywords/audience/get/)：$0.0025/次
- [抖音巨量算数关键词热度趋势](https://okdata.online/zh/apis/douyin/index/keywords/history/)：$0.007/次 · 每页约 1 条结果
- [抖音巨量算数关联词](https://okdata.online/zh/apis/douyin/index/keywords/related/)：$0.0025/次 · 每页约 170 条结果
- [抖音巨量算数实时热点](https://okdata.online/zh/apis/douyin/index/trends/list/)：$0.0025/次 · 每页约 30 条榜单
- [抖音巨量算数关键词热门视频](https://okdata.online/zh/apis/douyin/index/videos/search/)：$0.0025/次 · 每页约 20 条视频
- [抖音达人互动与粉丝趋势](https://okdata.online/zh/apis/douyin/users/history/)：$0.0025/次
- [抖音星图达人资料](https://okdata.online/zh/apis/douyin/xingtu/creators/get/)：$0.005/次
- [抖音星图达人粉丝画像](https://okdata.online/zh/apis/douyin/xingtu/creators/audience/get/)：$0.005/次
- [抖音星图达人传播数据](https://okdata.online/zh/apis/douyin/xingtu/creators/metrics/)：$0.005/次
- [抖音星图达人作品表现](https://okdata.online/zh/apis/douyin/xingtu/creators/videos/list/)：$0.009/次 · 每页约 20 条视频
- [抖音星图达人内容热词](https://okdata.online/zh/apis/douyin/xingtu/creators/keywords/get/)：$0.0025/次
- [抖音星图达人星图指数](https://okdata.online/zh/apis/douyin/xingtu/creators/scores/get/)：$0.009/次
- [抖音星图达人内容分布](https://okdata.online/zh/apis/douyin/xingtu/creators/content_mix/get/)：$0.005/次
- [抖音星图达人转化能力](https://okdata.online/zh/apis/douyin/xingtu/creators/conversion/get/)：$0.005/次
- [抖音星图营销活动日历](https://okdata.online/zh/apis/douyin/xingtu/campaigns/list/)：$0.005/次 · 每页约 40 条结果
- [抖音星图视频数据报告](https://okdata.online/zh/apis/douyin/xingtu/videos/get/)：$0.005/次
- [抖音星图达人评论热词](https://okdata.online/zh/apis/douyin/xingtu/creators/comment_keywords/get/)：$0.0025/次
- [抖音星图达人转化视频](https://okdata.online/zh/apis/douyin/xingtu/creators/conversion_videos/list/)：$0.005/次 · 每页约 10 条结果
- [抖音星图相似达人](https://okdata.online/zh/apis/douyin/xingtu/creators/similar/)：$0.0035/次 · 每页约 12 位达人
- [抖音星图达人榜](https://okdata.online/zh/apis/douyin/xingtu/creators/trending/)：$0.0025/次 · 每页约 5 位达人
- [抖音星图营销活动详情](https://okdata.online/zh/apis/douyin/xingtu/campaigns/get/)：$0.0025/次
- [抖音直播间信息](https://okdata.online/zh/apis/douyin/live/rooms/get/)：$0.0025/次
- [抖音账号开播状态](https://okdata.online/zh/apis/douyin/live/users/get/)：$0.005/次
- [抖音主播直播数据](https://okdata.online/zh/apis/douyin/live/streamers/metrics/)：$0.06/次
- [抖音图文搜索](https://okdata.online/zh/apis/douyin/image_posts/search/)：$0.045/次 · 每页约 10 条帖子
- [抖音直播搜索](https://okdata.online/zh/apis/douyin/live/rooms/search/)：$0.075/次 · 每页约 10 条结果
- [抖音视频转文字](https://okdata.online/zh/apis/douyin/videos/transcript/get/)：$0.06/次
- [抖音图文作品图片取文字](https://okdata.online/zh/apis/douyin/notes/text/get/)：$0.009/次
- [抖音视频画面文字](https://okdata.online/zh/apis/douyin/videos/screen_text/get/)：$0.016/次
- [抖音话题搜索](https://okdata.online/zh/apis/douyin/hashtags/search/)：$0.022/次 · 每页约 20 条结果
- [抖音音乐搜索](https://okdata.online/zh/apis/douyin/music/search/)：$0.022/次 · 每页约 10 条结果
- [抖音音乐详情](https://okdata.online/zh/apis/douyin/music/get/)：$0.0025/次
- [抖音视频/图集文件地址](https://okdata.online/zh/apis/douyin/videos/media/get/)：$0.0025/次
- [抖音热点榜](https://okdata.online/zh/apis/douyin/hotspots/list/)：$0.0025/次 · 每页约 50 条榜单
- [抖音话题热榜](https://okdata.online/zh/apis/douyin/hashtags/trending/)：$0.0025/次 · 每页约 20 条结果
- [抖音热门账号榜](https://okdata.online/zh/apis/douyin/users/trending/)：$0.0025/次 · 每页约 20 个账号
- [抖音音乐榜](https://okdata.online/zh/apis/douyin/music/trending/)：$0.0025/次 · 每页约 50 条结果
- [抖音音乐下的视频](https://okdata.online/zh/apis/douyin/music/videos/list/)：$0.0025/次 · 每页约 20 条视频
- [抖音合集详情](https://okdata.online/zh/apis/douyin/mixes/get/)：$0.0025/次
- [抖音合集视频](https://okdata.online/zh/apis/douyin/mixes/videos/list/)：$0.0025/次 · 每页约 15 条视频
- [抖音短剧详情](https://okdata.online/zh/apis/douyin/series/get/)：$0.0025/次
- [抖音短剧分集](https://okdata.online/zh/apis/douyin/series/videos/list/)：$0.0025/次 · 每页约 15 条视频
- [抖音视频评论关键词](https://okdata.online/zh/apis/douyin/videos/comment_keywords/list/)：$0.0025/次 · 每页约 20 条榜单
- [抖音视频弹幕](https://okdata.online/zh/apis/douyin/videos/danmaku/list/)：$0.0025/次 · 每页约 50 条结果
- [抖音热门道具榜](https://okdata.online/zh/apis/douyin/props/trending/)：$0.0025/次 · 每页约 20 条榜单
- [抖音品牌热榜](https://okdata.online/zh/apis/douyin/brands/trending/)：$0.0025/次 · 每页约 30 条榜单
- [抖音话题详情](https://okdata.online/zh/apis/douyin/hashtags/get/)：$0.0025/次
- [抖音账号的短剧](https://okdata.online/zh/apis/douyin/users/series/list/)：$0.0025/次 · 每页约 20 条结果
- [抖音账号的合集](https://okdata.online/zh/apis/douyin/users/mixes/list/)：$0.0025/次 · 每页约 20 条结果
- [抖音推荐视频](https://okdata.online/zh/apis/douyin/videos/recommended/list/)：$0.0025/次 · 每页约 16 条帖子
- [抖音巨量算数相似达人](https://okdata.online/zh/apis/douyin/index/creators/similar/)：$0.0035/次 · 每页约 20 位达人
- [抖音账号粉丝爱看的话题](https://okdata.online/zh/apis/douyin/users/fans/interest_topics/list/)：$0.0025/次 · 每页约 20 条结果
- [抖音账号粉丝还关注的账号](https://okdata.online/zh/apis/douyin/users/fans/interest_accounts/list/)：$0.0025/次 · 每页约 20 个账号
- [抖音账号粉丝搜索的词](https://okdata.online/zh/apis/douyin/users/fans/interest_searches/list/)：$0.0025/次 · 每页约 100 条榜单
- [抖音视频逐日数据](https://okdata.online/zh/apis/douyin/videos/history/)：$0.007/次
- [抖音巨量算数视频数据](https://okdata.online/zh/apis/douyin/videos/index/)：$0.0025/次
- [抖音巨量算数垂类热词和热门话题](https://okdata.online/zh/apis/douyin/index/verticals/trending/)：$0.0025/次 · 每页约 50 条榜单
- [抖音巨量算数热点详情](https://okdata.online/zh/apis/douyin/index/hotspots/get/)：$0.0025/次
- [抖音短剧榜](https://okdata.online/zh/apis/douyin/series/trending/)：$0.0025/次 · 每页约 16 条结果
- [抖音热榜历史](https://okdata.online/zh/apis/douyin/hotspots/history/)：$0.0025/次 · 每页约 300 条榜单
- [抖音分类作品榜](https://okdata.online/zh/apis/douyin/categories/videos/trending/)：$0.022/次 · 每页约 50 条视频
- [抖音创作者活动](https://okdata.online/zh/apis/douyin/creator/campaigns/list/)：$0.0025/次 · 每页约 15 条结果
- [抖音创作者活动详情](https://okdata.online/zh/apis/douyin/creator/campaigns/get/)：$0.0025/次
- [抖音创作者课程](https://okdata.online/zh/apis/douyin/creator/courses/list/)：$0.0025/次 · 每页约 24 条帖子
- [抖音热点日历](https://okdata.online/zh/apis/douyin/hot_calendar/list/)：$0.0025/次 · 每页约 20 条结果
- [抖音热点日历详情](https://okdata.online/zh/apis/douyin/hot_calendar/get/)：$0.0025/次
- [巨量算数报告搜索](https://okdata.online/zh/apis/douyin/index/reports/search/)：$0.0025/次 · 每页约 16 条帖子
- [巨量算数报告详情](https://okdata.online/zh/apis/douyin/index/reports/get/)：$0.0025/次
- [巨量算数相关报告](https://okdata.online/zh/apis/douyin/index/reports/related/)：$0.0025/次 · 每页约 4 条帖子
- [抖音评论搜索](https://okdata.online/zh/apis/douyin/comments/search/)：$0.022/次 · 每页约 10 条评论
- [抖音经验搜索](https://okdata.online/zh/apis/douyin/experiences/search/)：$0.022/次 · 每页约 10 条帖子
- [抖音 DOU+ 视频榜](https://okdata.online/zh/apis/douyin/douplus/videos/trending/)：$0.0025/次 · 每页约 40 条视频
- [抖音 DOU+ 达人搜索](https://okdata.online/zh/apis/douyin/douplus/creators/search/)：$0.0025/次 · 每页约 20 个账号
- [抖音热门内容词视频](https://okdata.online/zh/apis/douyin/hotspots/words/videos/list/)：$0.005/次 · 每页约 30 条视频
- [抖音账号数据概览](https://okdata.online/zh/apis/douyin/users/metrics/)：$0.0035/次
- [抖音星图达人连接用户](https://okdata.online/zh/apis/douyin/xingtu/creators/links/get/)：$0.045/次
- [抖音星图达人连接用户来源](https://okdata.online/zh/apis/douyin/xingtu/creators/link_sources/get/)：$0.045/次
- [抖音星图达人接单行业](https://okdata.online/zh/apis/douyin/xingtu/creators/order_industries/get/)：$0.045/次
- [抖音星图达人带货商品榜](https://okdata.online/zh/apis/douyin/xingtu/creators/products/list/)：$0.06/次 · 每页约 10 个商品
- [抖音星图主播搜索](https://okdata.online/zh/apis/douyin/xingtu/anchors/search/)：$0.0025/次 · 每页约 20 位达人
- [抖音星图达人直播观众画像](https://okdata.online/zh/apis/douyin/xingtu/creators/live_audience/get/)：$0.045/次
- [抖音星图内容趋势指南](https://okdata.online/zh/apis/douyin/xingtu/trend_guides/list/)：$0.005/次 · 每页约 71 条结果
- [抖音星图营销案例](https://okdata.online/zh/apis/douyin/xingtu/marketing_cases/list/)：$0.005/次 · 每页约 25 条结果
- [抖音星图达人种草数据](https://okdata.online/zh/apis/douyin/xingtu/creators/seeding/get/)：$0.045/次
- [抖音星图达人合作记录](https://okdata.online/zh/apis/douyin/xingtu/creators/cooperation/get/)：$0.045/次
- [抖音星图 MCN 机构](https://okdata.online/zh/apis/douyin/xingtu/mcns/search/)：$0.012/次 · 每页约 20 条结果
- [抖音视频逐秒留存](https://okdata.online/zh/apis/douyin/videos/retention/get/)：$0.007/次
