# B 站番剧影视片库 API

> 浏览 B 站片库：番剧（默认）、国创、电影、电视剧、纪录片或综艺，每页 20 部，可一页页翻；可按追番最多（默认）、播放最多、评分最高、最新上线（按上线日期）或最近更新排，也可反过来排（追番最少、播放最少、最早上线、最久未更新；评分最高没有反向）。每部带季 ID（ss…）、链接、标题、类型、封面，有评分时带 10 分制评分；ext 里有 media ID（可用于 bilibili.list.all_bangumi_reviews）、标题下的一句话、所选排序对应的 B 站数字（sort_label，如 554.2万追番、2.2亿次播放）、最新一集或上映信息（如 全11话、2022年6月30日上映）、是否完结、角标（如 大会员、独家）、是否会员专享、第一集的分集 ID（ep…）和片库里的总部数。某页不满 20 部不代表到底。

网页版：https://okdata.online/zh/apis/bilibili/bangumi/library/list/

- **接口**：`GET /v1/bilibili/list/bangumi_library`
- **ID**：`bilibili.list.bangumi_library`
- **价格**：$0.045/次 · 每页约 20 条结果
- **返回**：一页约 20 条结果（`data.items`，MediaTitle 对象）
- **状态**：预览
- **适合**：内容调研、热点研究

## 价格

每次调用 $0.045，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $2.25。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `type` | string: anime / chinese_anime / movie / documentary / tv_series / variety_show | 否 | `anime` | anime 番剧（默认）、chinese_anime 国创、movie 电影、documentary 纪录片、tv_series 电视剧、variety_show 综艺。 |
| `sort` | string: most_followed / most_viewed / top_rated / newest / recently_updated / least_followed / least_viewed / oldest / least_recently_updated | 否 | `most_followed` | most_followed 追番最多（默认）、most_viewed 播放最多、top_rated 评分最高、newest 最新上线（按上线日期）、recently_updated 最近更新；或反过来：least_followed 追番最少、least_viewed 播放最少、oldest 最早上线、least_recently_updated 最久未更新（评分最高没有反向）。 |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [MediaTitle](https://okdata.online/zh/docs/objects/media_title/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 数据库里的 ID：豆瓣条目 ID，或 IMDb 的 tt 开头 ID。其他条目接口直接用它。 |
| `url` | string | 条目页面地址。 |
| `title` | string | 片名，按所选语言（豆瓣为中文）。 |
| `original_title` | string \| null | 原名（有的话）。 |
| `type` | string \| null | 条目类型，数据库原文转成小写下划线：movie、tv_series、tv_episode、short 等。 |
| `year` | integer \| null | 上映年份（剧集为首播年份）。 |
| `rating` | number \| null | 平均评分，满分见 rating_max；评分人数太少时为 null。 |
| `rating_max` | number \| null | 评分满分（两者都是 10）。 |
| `rating_count` | integer \| null | 评分人数。 |
| `genres` | string[] \| null | 类型，数据库原文。 |
| `countries` | string[] \| null | 制片国家/地区，数据库原文。 |
| `runtime_minutes` | integer \| null | 片长（分钟）。 |
| `poster_url` | string \| null | 海报图片。 |
| `summary` | string \| null | 剧情简介。 |
| `directors` | string[] \| null | 导演（署名）。 |
| `cast` | string[] \| null | 主演（署名），按演职员表顺序。 |
| `rank` | integer \| null | 在榜单上的名次，从 1 开始；不是榜单时为 null。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl "https://api.okdata.online/v1/bilibili/list/bangumi_library" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/bilibili/list/bangumi_library",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/bilibili/list/bangumi_library');

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "bilibili.list.bangumi_library"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「B 站番剧影视片库」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "ss33802",
        "url": "https://www.bilibili.com/bangumi/play/ss33802",
        "title": "Re：从零开始的异世界生活 第二季 前半",
        "original_title": null,
        "type": "anime",
        "year": 2020,
        "rating": 9.7,
        "rating_max": 10,
        "rating_count": 126110,
        "genres": [
          "小说改",
          "穿越",
          "奇幻",
          "冒险"
        ],
        "countries": [
          "日本"
        ],
        "runtime_minutes": null,
        "poster_url": "https://i0.hdslb.com/bfs/bangumi/image/example.png",
        "summary": "我一定会拯救你。",
        "directors": [
          "渡边政治"
        ],
        "cast": [
          "小林裕介",
          "高桥李依"
        ],
        "rank": null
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
    "capability": "bilibili.list.bangumi_library",
    "result_status": "complete",
    "billing": {
      "amount": "0.045",
      "currency": "USD",
      "balance_after": "9.955"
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

### B 站番剧影视片库接口多少钱？

每次调用 $0.045，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $2.25。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.045 的调用。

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
- [B站分区视频](https://okdata.online/zh/apis/bilibili/categories/videos/list/)：$0.028/次 · 每页约 50 条视频
- [B站正在直播的直播间](https://okdata.online/zh/apis/bilibili/live/rooms/list/)：$0.028/次 · 每页约 30 条结果
- [B站话题搜索](https://okdata.online/zh/apis/bilibili/topics/search/)：$0.06/次 · 每页约 20 条结果
- [B站话题详情](https://okdata.online/zh/apis/bilibili/topics/get/)：$0.0025/次
- [B站搜索联想词](https://okdata.online/zh/apis/bilibili/keywords/related/)：$0.0025/次 · 每页约 10 条结果
- [B站会员购演出和展览](https://okdata.online/zh/apis/bilibili/events/list/)：$0.028/次 · 每页约 16 条结果
- [B站会员购活动场次和票档](https://okdata.online/zh/apis/bilibili/events/get/)：$0.0025/次
- [B 站番剧分集列表](https://okdata.online/zh/apis/bilibili/bangumi/episodes/list/)：$0.028/次 · 每页约 20 条帖子
- [B 站番剧影视热门榜](https://okdata.online/zh/apis/bilibili/bangumi/ranking/list/)：$0.095/次 · 每页约 100 条结果
- [B 站番剧全部点评](https://okdata.online/zh/apis/bilibili/bangumi/reviews/all/list/)：$0.022/次 · 每页约 20 条评价
