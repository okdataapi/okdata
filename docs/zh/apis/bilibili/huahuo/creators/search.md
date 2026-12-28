# B 站花火 UP 主搜索 API

> 在 B 站官方商单平台花火上按内容关键词，或按昵称、UID 搜 UP 主，每页 20 位：昵称、头像、地区、性别、粉丝数和近期涨粉、平均播放、互动率、内容标签，以及植入视频和定制视频报价（元）。

网页版：https://okdata.online/zh/apis/bilibili/huahuo/creators/search/

- **接口**：`GET /v1/bilibili/huahuo/creators/search`
- **ID**：`bilibili.huahuo.creators.search`
- **价格**：$0.028/次 · 每页约 20 位达人
- **返回**：一页约 20 位达人（`data.items`，Creator 对象）
- **状态**：预览
- **适合**：找博主

## 价格

每次调用 $0.028，返回一页，约 20 位达人。抓 1,000 位达人大约要 50 次调用，合计 $1.40。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 关键词，和在平台搜索框里输入的一样。（例：`露营`） |
| `by` | string: content / name | 否 | `content` | 关键词匹配什么：UP 主做的内容（默认），或昵称和 UID（多个用英文逗号分隔）。 |
| `sort` | string: followers / median_views / engagement_rate | 否 |  | 粉丝最多、播放中位数最高或互动率最高的在前；不填按花火默认顺序。 |
| `min_followers` | string | 否 |  | 只要粉丝数不少于这个数的。（例：`10000`） |
| `max_followers` | string | 否 |  | 只要粉丝数不超过这个数的。（例：`500000`） |
| `price_min` | string | 否 |  | 只要标准报价不低于这个数（元）的。（例：`1000`） |
| `price_max` | string | 否 |  | 只要标准报价不超过这个数（元）的。（例：`5000`） |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Creator](https://okdata.online/zh/docs/objects/creator/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 达人广场里的达人 ID，其他达人广场接口用它。 |
| `url` | string | 达人在达人广场的主页。 |
| `account_id` | string \| null | 达人在平台上的账号 ID（达人广场给出时）：抖音是 douyin.users.get 用的 sec_uid（MS4w 开头），小红书是用户 ID。 |
| `username` | string \| null | 平台上的用户名或号（有的话）。 |
| `name` | string | 昵称。 |
| `avatar_url` | string \| null | 头像图片地址。 |
| `location` | string \| null | 达人所在地。 |
| `gender` | string \| null | 达人广场标注的性别。 |
| `followers` | integer \| null | 粉丝数。 |
| `categories` | string[] \| null | 达人广场的内容类目，平台原文。 |
| `engagement_rate` | number \| null | 近期作品的互动率，0 到 1（0.038 即 3.8%）。 |
| `median_views` | integer \| null | 近期日常作品的播放或阅读中位数。 |
| `median_engagements` | integer \| null | 近期日常作品的互动中位数（赞、评、藏、转）。 |
| `rates` | Rate[] \| null | 公开的合作报价；达人广场不展示时为 null。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/bilibili/huahuo/creators/search" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=露营'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/bilibili/huahuo/creators/search",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "露营"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["name"], row["followers"], row["engagement_rate"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/bilibili/huahuo/creators/search');
url.searchParams.set('query', "露营");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.name, row.followers, row.engagement_rate);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "bilibili.huahuo.creators.search",
    "query": "露营"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「B 站花火 UP 主搜索」挑出十个互动好、报价划算的达人，附报价。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "189467457",
        "url": "https://space.bilibili.com/189467457",
        "account_id": "189467457",
        "username": null,
        "name": "科技回声",
        "avatar_url": "https://cdn.example.com/avatar/creator.jpg",
        "location": "广东 广州",
        "gender": "male",
        "followers": 148258,
        "categories": [
          "科技",
          "数码"
        ],
        "engagement_rate": 0.0347,
        "median_views": null,
        "median_engagements": null,
        "rates": [
          {
            "type": "integrated_video",
            "name": "植入视频",
            "price": 6800,
            "currency": "CNY",
            "available": true,
            "settlement": "固定价格"
          }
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
    "capability": "bilibili.huahuo.creators.search",
    "result_status": "complete",
    "billing": {
      "amount": "0.028",
      "currency": "USD",
      "balance_after": "9.972"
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

### B 站花火 UP 主搜索接口多少钱？

每次调用 $0.028，返回一页，约 20 位达人。抓 1,000 位达人大约要 50 次调用，合计 $1.40。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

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
- [B 站番剧影视片库](https://okdata.online/zh/apis/bilibili/bangumi/library/list/)：$0.045/次 · 每页约 20 条结果
- [B 站番剧影视热门榜](https://okdata.online/zh/apis/bilibili/bangumi/ranking/list/)：$0.095/次 · 每页约 100 条结果
- [B 站番剧全部点评](https://okdata.online/zh/apis/bilibili/bangumi/reviews/all/list/)：$0.022/次 · 每页约 20 条评价
