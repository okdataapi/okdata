# Twitch 分类下的直播 API

> Twitch 某个分类（游戏，或 Just Chatting、Music……）下正在直播的频道，观看人数多的在前，每页 10 个：直播标题、当前观看人数、开播时间，以及频道和粉丝数。category 填 twitch.trending.categories 给出的名称。

网页版：https://okdata.online/zh/apis/twitch/categories/streams/list/

- **接口**：`GET /v1/twitch/list/category_streams`
- **ID**：`twitch.list.category_streams`
- **价格**：$0.0035/次 · 每页约 10 条结果
- **返回**：一页约 10 条结果（`data.items`，LiveRoom 对象）
- **状态**：预览
- **适合**：找博主、热点研究

## 价格

每次调用 $0.0035，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $0.35。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `category` | string | 是 |  | Twitch 分类（游戏）名称，和 Twitch 的写法完全一致：Just Chatting、Fortnite、League of Legends……（例：`Just Chatting`） |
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
curl -G "https://api.okdata.online/v1/twitch/list/category_streams" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'category=Just Chatting'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/twitch/list/category_streams",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"category": "Just Chatting"},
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
const url = new URL('https://api.okdata.online/v1/twitch/list/category_streams');
url.searchParams.set('category', "Just Chatting");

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
    "capability": "twitch.list.category_streams",
    "category": "Just Chatting"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Twitch 分类下的直播」看现在是不是在播、有多少人在看、几点开播的。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "321706191966",
        "url": "https://www.twitch.tv/trailkit",
        "status": "live",
        "title": "Winter camping, packing the sled",
        "category": "Just Chatting",
        "cover_url": null,
        "host": {
          "id": "105458682",
          "username": "trailkit",
          "name": "TrailKit",
          "avatar_url": "https://static-cdn.jtvnw.net/jtv_user_pictures/trailkit-profile_image-150x150.jpeg",
          "followers": 182300,
          "verified": null
        },
        "started_at": "2026-12-22T00:05:10Z",
        "rank": null,
        "metrics": {
          "viewers": 36612,
          "total_viewers": null,
          "likes": null,
          "heat": null,
          "products": null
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
    "capability": "twitch.list.category_streams",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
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

### Twitch 分类下的直播接口多少钱？

每次调用 $0.0035，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $0.35。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0035 的调用。

### 需要Twitch账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Twitch上的公开数据，不会用到你自己的Twitch账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Twitch不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Twitch的其他接口

- [Twitch 剪辑详情](https://okdata.online/zh/apis/twitch/clips/get/)：$0.005/次
- [Twitch 主播开播状态](https://okdata.online/zh/apis/twitch/live/users/get/)：$0.005/次
- [Twitch 频道精彩片段](https://okdata.online/zh/apis/twitch/users/clips/list/)：$0.0035/次 · 每页约 10 条帖子
- [Twitch 热门分类](https://okdata.online/zh/apis/twitch/categories/trending/)：$0.0035/次 · 每页约 10 条榜单
- [Twitch 热门直播](https://okdata.online/zh/apis/twitch/streams/trending/)：$0.0035/次 · 每页约 10 条结果
