# 快手直播搜索 API

> 按关键词搜快手正在直播的直播间，每页 10 个：直播间 ID、标题、封面、开播时间和点赞数，以及主播（用户 ID，即 kuaishou.get.user 用的那个，昵称和头像）。

网页版：https://okdata.online/zh/apis/kuaishou/live/search/

- **接口**：`GET /v1/kuaishou/search/live_rooms`
- **ID**：`kuaishou.search.live_rooms`
- **价格**：$0.022/次 · 每页约 10 条结果
- **返回**：一页约 10 条结果（`data.items`，LiveRoom 对象）
- **状态**：预览
- **适合**：找博主、竞品监控

## 价格

每次调用 $0.022，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $2.20。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 关键词，和在平台搜索框里输入的一样。（例：`美食`） |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [LiveRoom](https://okdata.online/zh/docs/objects/live_room/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string \| null | 直播间 ID，取直播间信息的接口直接用它。平台没给直播间时为 null：账号没在播，或榜单上这一条只链到主播。 |
| `url` | string \| null | 直播间网页地址；平台没有直播间网页时为 null。 |
| `status` | string | live：正在直播；offline：没在播（这时其余字段是平台还保留的上一场的信息）。 |
| `title` | string \| null | 主播设置的直播间标题。 |
| `category` | string \| null | 直播分类或游戏，平台原文（Twitch 的游戏分类、B 站的分区）；平台不给时为 null。 |
| `cover_url` | string \| null | 封面图。 |
| `host` | AccountRef | 主播的公开账号。 |
| `started_at` | string \| null | 本场（或上一场）开播时间，ISO 8601，UTC。 |
| `rank` | integer \| null | 在榜单上的名次，从 1 开始；不是榜单时为 null。 |
| `metrics` | LiveMetrics | 抓取时的直播间整体数据；平台不给的为 null。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/kuaishou/search/live_rooms" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=美食'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/kuaishou/search/live_rooms",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "美食"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["status"], row["title"], row["metrics"]["viewers"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/kuaishou/search/live_rooms');
url.searchParams.set('query', "美食");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.status, row.title, row.metrics.viewers);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "kuaishou.search.live_rooms",
    "query": "美食"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「快手直播搜索」看现在是不是在播、有多少人在看、几点开播的。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "80017709309",
        "url": "https://live.douyin.com/80017709309",
        "status": "live",
        "title": "冬季露营装备专场",
        "category": null,
        "cover_url": "https://cdn.example.com/live/cover.jpg",
        "host": {
          "id": "1096637401",
          "username": "qingzhuang_tubu",
          "name": "轻装徒步",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 182300,
          "verified": true
        },
        "started_at": "2026-11-19T01:12:00Z",
        "rank": null,
        "metrics": {
          "viewers": 5133,
          "total_viewers": 100000,
          "likes": 274097,
          "heat": null,
          "products": 349
        }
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
    "capability": "kuaishou.search.live_rooms",
    "result_status": "complete",
    "billing": {
      "amount": "0.022",
      "currency": "USD",
      "balance_after": "9.978"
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

### 快手直播搜索接口多少钱？

每次调用 $0.022，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $2.20。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.022 的调用。

### 需要快手账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是快手上的公开数据，不会用到你自己的快手账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 快手不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 快手的其他接口

- [快手视频搜索](https://okdata.online/zh/apis/kuaishou/videos/search/)：$0.022/次 · 每页约 10 条视频
- [快手作品详情](https://okdata.online/zh/apis/kuaishou/videos/get/)：$0.0025/次
- [快手作品评论](https://okdata.online/zh/apis/kuaishou/videos/comments/list/)：$0.0025/次 · 每页约 20 条评论
- [快手评论回复](https://okdata.online/zh/apis/kuaishou/comments/replies/list/)：$0.0025/次 · 每页约 20 条评论
- [快手账号信息](https://okdata.online/zh/apis/kuaishou/users/get/)：$0.022/次
- [快手账号搜索](https://okdata.online/zh/apis/kuaishou/users/search/)：$0.022/次 · 每页约 20 个账号
- [快手账号作品](https://okdata.online/zh/apis/kuaishou/users/videos/list/)：$0.022/次 · 每页约 20 条视频
- [快手热榜](https://okdata.online/zh/apis/kuaishou/trends/list/)：$0.0025/次 · 每页约 51 条榜单
- [快手账号开播状态](https://okdata.online/zh/apis/kuaishou/live/users/get/)：$0.0025/次
- [快手直播榜](https://okdata.online/zh/apis/kuaishou/live/rooms/trending/)：$0.0025/次 · 每页约 50 条结果
- [快手购物榜热销商品](https://okdata.online/zh/apis/kuaishou/live/products/trending/)：$0.0025/次 · 每页约 50 个商品
- [快手视频转文字](https://okdata.online/zh/apis/kuaishou/videos/transcript/get/)：$0.06/次
- [快手视频文件地址](https://okdata.online/zh/apis/kuaishou/videos/media/get/)：$0.0025/次
- [快手分类热榜](https://okdata.online/zh/apis/kuaishou/hotspots/list/)：$0.0025/次 · 每页约 50 条榜单
- [快手品牌榜](https://okdata.online/zh/apis/kuaishou/brands/trending/)：$0.0025/次 · 每页约 50 条榜单
- [快手音乐榜](https://okdata.online/zh/apis/kuaishou/music/trending/)：$0.0025/次 · 每页约 25 条结果
- [快手热搜人物榜](https://okdata.online/zh/apis/kuaishou/users/trending/)：$0.0025/次 · 每页约 50 个账号
- [快手精选推荐](https://okdata.online/zh/apis/kuaishou/home/videos/list/)：$0.0025/次 · 每页约 4 条视频
- [快手音乐搜索](https://okdata.online/zh/apis/kuaishou/music/search/)：$0.022/次 · 每页约 48 条结果
- [快手图文作品搜索](https://okdata.online/zh/apis/kuaishou/images/search/)：$0.022/次 · 每页约 20 条帖子
- [快手小店商品详情](https://okdata.online/zh/apis/kuaishou/products/get/)：$0.035/次
- [快手小店商品带图评价](https://okdata.online/zh/apis/kuaishou/products/reviews/list/)：$0.035/次 · 每页约 10 条评价
- [快手小店店铺资料](https://okdata.online/zh/apis/kuaishou/shops/get/)：$0.012/次
