# 视频号开播状态 API

> 按账号 ID 查视频号此刻是否在直播。在播时带直播 ID、标题、开播时间、点赞数、累计观看人数和封面。以往的直播见 wechat_channels.users.live_replays.list。

网页版：https://okdata.online/zh/apis/wechat_channels/live/users/get/

- **接口**：`GET /v1/wechat_channels/live/users/get`
- **ID**：`wechat_channels.live.users.get`
- **价格**：$0.022/次
- **返回**：一个 LiveRoom 对象（`data.item`）
- **状态**：预览
- **适合**：竞品监控

## 价格

每次调用 $0.022，返回一个结果。查 1,000 次共 $22.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 账号 ID：v2_ 开头、@finder 结尾。用 wechat_channels.users.search 按名称找，或读作品的 author.id。（例：`v2_060000231003b20faec8c7e78d10cad5c60ce835b07750c30d46f2375d2e2b76d9fd609427c4@finder`） |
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
curl -G "https://api.okdata.online/v1/wechat_channels/live/users/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=v2_060000231003b20faec8c7e78d10cad5c60ce835b07750c30d46f2375d2e2b76d9fd609427c4@finder'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/wechat_channels/live/users/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "v2_060000231003b20faec8c7e78d10cad5c60ce835b07750c30d46f2375d2e2b76d9fd609427c4@finder"},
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
const url = new URL('https://api.okdata.online/v1/wechat_channels/live/users/get');
url.searchParams.set('id', "v2_060000231003b20faec8c7e78d10cad5c60ce835b07750c30d46f2375d2e2b76d9fd609427c4@finder");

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
    "capability": "wechat_channels.live.users.get",
    "id": "v2_060000231003b20faec8c7e78d10cad5c60ce835b07750c30d46f2375d2e2b76d9fd609427c4@finder"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「视频号开播状态」看现在是不是在播、有多少人在看、几点开播的。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "1214317309080180172",
      "url": null,
      "status": "live",
      "title": "周末露营装备直播",
      "category": null,
      "cover_url": "https://cdn.example.com/live/cover.jpg",
      "host": {
        "id": "v2_060000231003b20faec8c6e4811dc1d4c602ee30b0771bbcf220c67926bb76ab7702ac335a53@finder",
        "username": null,
        "name": "轻装徒步",
        "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
        "followers": null,
        "verified": true
      },
      "started_at": "2026-11-19T01:12:00Z",
      "rank": null,
      "metrics": {
        "viewers": null,
        "total_viewers": 174694,
        "likes": 110443,
        "heat": null,
        "products": null
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "wechat_channels.live.users.get",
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

### 视频号开播状态接口多少钱？

每次调用 $0.022，返回一个结果。查 1,000 次共 $22.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要微信视频号账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是微信视频号上的公开数据，不会用到你自己的微信视频号账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 微信视频号不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 微信视频号的其他接口

- [视频号视频搜索](https://okdata.online/zh/apis/wechat_channels/videos/search/)：$0.022/次 · 每页约 10 条视频
- [视频号账号搜索](https://okdata.online/zh/apis/wechat_channels/users/search/)：$0.022/次 · 每页约 1 个账号
- [视频号账号信息](https://okdata.online/zh/apis/wechat_channels/users/get/)：$0.022/次
- [视频号账号作品](https://okdata.online/zh/apis/wechat_channels/users/videos/list/)：$0.045/次 · 每页约 15 条视频
- [视频号作品详情](https://okdata.online/zh/apis/wechat_channels/videos/get/)：$0.022/次
- [视频号作品评论](https://okdata.online/zh/apis/wechat_channels/videos/comments/list/)：$0.022/次 · 每页约 25 条评论
- [视频号评论回复](https://okdata.online/zh/apis/wechat_channels/comments/replies/list/)：$0.022/次 · 每页约 20 条评论
- [视频号直播回放](https://okdata.online/zh/apis/wechat_channels/users/live_replays/list/)：$0.022/次 · 每页约 48 条帖子
- [视频号作品分享链接](https://okdata.online/zh/apis/wechat_channels/videos/share_link/get/)：$0.022/次
- [视频号账号合集](https://okdata.online/zh/apis/wechat_channels/users/collections/list/)：$0.022/次 · 每页约 7 条结果
- [视频号合集视频](https://okdata.online/zh/apis/wechat_channels/collections/videos/list/)：$0.022/次 · 每页约 20 条视频
- [视频号作品互动数据](https://okdata.online/zh/apis/wechat_channels/videos/metrics/)：$0.022/次
- [互选视频号达人详情](https://okdata.online/zh/apis/wechat_channels/huxuan/creators/get/)：$0.095/次
- [互选视频号达人作品](https://okdata.online/zh/apis/wechat_channels/huxuan/creators/videos/list/)：$0.19/次 · 每页约 20 条视频
- [互选视频号视频数据](https://okdata.online/zh/apis/wechat_channels/huxuan/videos/get/)：$0.095/次
- [互选视频号热门内容](https://okdata.online/zh/apis/wechat_channels/huxuan/videos/trending/)：$0.095/次 · 每页约 48 条视频
- [视频号直播间详情](https://okdata.online/zh/apis/wechat_channels/live/rooms/get/)：$0.022/次
- [视频号号内搜索](https://okdata.online/zh/apis/wechat_channels/users/videos/search/)：$0.022/次 · 每页约 20 条视频
- [视频号视频文件地址](https://okdata.online/zh/apis/wechat_channels/videos/media/get/)：$0.022/次
- [视频号视频转文字](https://okdata.online/zh/apis/wechat_channels/videos/transcript/get/)：$0.19/次
