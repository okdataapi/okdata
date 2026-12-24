# X 账号直播状态 API

> 按用户名查 X 账号此刻是否在直播。在播时带直播 ID 和链接、标题、开播时间和在看人数；没在播时返回 status 为 offline。

网页版：https://okdata.online/zh/apis/x/live/users/get/

- **接口**：`GET /v1/x/get/user_live`
- **ID**：`x.get.user_live`
- **价格**：$0.0025/次
- **返回**：一个 LiveRoom 对象（`data.item`）
- **状态**：预览
- **适合**：竞品监控

## 价格

每次调用 $0.0025，返回一个结果。查 1,000 次共 $2.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `username` | string | 是 |  | X 用户名，带不带 @ 都行。（例：`NASA`） |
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
curl -G "https://api.okdata.online/v1/x/get/user_live" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'username=NASA'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/x/get/user_live",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"username": "NASA"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["status"], row["title"], row["metrics"]["viewers"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/x/get/user_live');
url.searchParams.set('username', "NASA");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.status, row.title, row.metrics.viewers);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "x.get.user_live",
    "username": "NASA"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「X 账号直播状态」看现在是不是在播、有多少人在看、几点开播的。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "80017709309",
      "url": "https://live.douyin.com/80017709309",
      "status": "live",
      "title": "冬季露营装备专场",
      "category": null,
      "cover_url": "https://cdn.example.com/live/cover.jpg",
      "host": {
        "id": "1450012345678901248",
        "username": "trailkit",
        "name": "Trail Kit",
        "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
        "followers": 18230,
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
  },
  "warnings": [],
  "meta": {
    "capability": "x.get.user_live",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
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

### X 账号直播状态接口多少钱？

每次调用 $0.0025，返回一个结果。查 1,000 次共 $2.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要X（推特）账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是X（推特）上的公开数据，不会用到你自己的X（推特）账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### X（推特）不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## X（推特）的其他接口

- [X 帖子详情](https://okdata.online/zh/apis/x/posts/get/)：$0.0025/次
- [X 帖子搜索](https://okdata.online/zh/apis/x/posts/search/)：$0.006/次 · 每页约 20 条帖子
- [X 账号信息](https://okdata.online/zh/apis/x/users/get/)：$0.0025/条 · 每次最多 $0.25
- [X 账号帖子列表](https://okdata.online/zh/apis/x/users/posts/list/)：$0.0025/次 · 每页约 20 条帖子
- [X 帖子回复](https://okdata.online/zh/apis/x/posts/replies/list/)：$0.0035/次 · 每页约 35 条帖子
- [X 帖子引用](https://okdata.online/zh/apis/x/posts/quotes/list/)：$0.00033/条 · 每次最多 $0.0066
- [X 长文](https://okdata.online/zh/apis/x/posts/article/get/)：$0.0025/次
- [X 对话串](https://okdata.online/zh/apis/x/threads/posts/list/)：$0.005/次 · 每页约 100 条帖子
- [X 账号搜索](https://okdata.online/zh/apis/x/users/search/)：$0.00044/条 · 每次最多 $0.0088
- [X 账号被提及](https://okdata.online/zh/apis/x/users/mentions/list/)：$0.00033/条 · 每次最多 $0.0066
- [X 列表帖子](https://okdata.online/zh/apis/x/lists/posts/list/)：$0.0035/次 · 每页约 100 条帖子
- [X 社群资料](https://okdata.online/zh/apis/x/communities/get/)：$0.0025/次
- [X 社群帖子](https://okdata.online/zh/apis/x/communities/posts/list/)：$0.00033/条 · 每次最多 $0.0066
- [X 社群搜索](https://okdata.online/zh/apis/x/communities/search/)：$0.0025/次 · 每页约 20 条结果
- [X 账号转发](https://okdata.online/zh/apis/x/users/reposts/list/)：$0.0025/次 · 每页约 20 条帖子
- [X 视频转文字](https://okdata.online/zh/apis/x/posts/transcript/get/)：$0.06/次
- [X 账号媒体帖子](https://okdata.online/zh/apis/x/users/media/list/)：$0.0035/次 · 每页约 20 条帖子
- [X 账号回复](https://okdata.online/zh/apis/x/users/replies/list/)：$0.0035/次 · 每页约 20 条帖子
- [X 列表资料](https://okdata.online/zh/apis/x/lists/get/)：$0.035/次
- [X 热门账号榜](https://okdata.online/zh/apis/x/users/trending/)：$0.022/次 · 每页约 20 个账号
- [X 一周浏览量榜](https://okdata.online/zh/apis/x/posts/trending/)：$0.0035/次 · 每页约 20 条帖子
