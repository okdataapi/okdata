# 拼多多直播间榜 API

> 直播频道上的直播间，一次返回约 16 个，多是正在直播的店铺，所有人看到的都一样：标题、封面、开播店铺和累计观看人数（以万为单位的是约数，ext 里会标出）。

网页版：https://okdata.online/zh/apis/pinduoduo/live/rooms/list/

- **接口**：`GET /v1/pinduoduo/list/live_rooms`
- **ID**：`pinduoduo.list.live_rooms`
- **价格**：$0.06/次 · 每页约 16 条结果
- **返回**：一页约 16 条结果（`data.items`，LiveRoom 对象）
- **状态**：预览
- **适合**：竞品监控

## 价格

每次调用 $0.06，返回一页，约 16 条结果。抓 1,000 条结果大约要 63 次调用，合计 $3.78。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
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
curl "https://api.okdata.online/v1/pinduoduo/list/live_rooms" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/pinduoduo/list/live_rooms",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/pinduoduo/list/live_rooms');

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
    "capability": "pinduoduo.list.live_rooms"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「拼多多直播间榜」看现在是不是在播、有多少人在看、几点开播的。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1037027067",
        "url": null,
        "status": "live",
        "title": "直播好物",
        "category": null,
        "cover_url": "https://commimg.pddpic.com/live-cover-image/example.jpg",
        "host": {
          "id": "814569418",
          "username": null,
          "name": "收纳好物旗舰店",
          "avatar_url": null,
          "followers": 182300,
          "verified": true
        },
        "started_at": null,
        "rank": 1,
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
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "pinduoduo.list.live_rooms",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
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

### 拼多多直播间榜接口多少钱？

每次调用 $0.06，返回一页，约 16 条结果。抓 1,000 条结果大约要 63 次调用，合计 $3.78。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.06 的调用。

### 需要拼多多账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是拼多多上的公开数据，不会用到你自己的拼多多账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 拼多多不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 拼多多的其他接口

- [拼多多百亿补贴商品](https://okdata.online/zh/apis/pinduoduo/subsidy/products/list/)：$0.06/次 · 每页约 20 个商品
- [拼多多百亿补贴判定](https://okdata.online/zh/apis/pinduoduo/subsidy/checks/list/)：$0.012/次 · 每页约 2 个商品
- [拼多多限时秒杀商品](https://okdata.online/zh/apis/pinduoduo/flash_sales/products/list/)：$0.06/次 · 每页约 18 个商品
- [拼多多频道栏目](https://okdata.online/zh/apis/pinduoduo/channels/list/)：$0.007/次 · 每页约 320 条结果
- [拼多多频道栏目商品](https://okdata.online/zh/apis/pinduoduo/channels/products/list/)：$0.06/次 · 每页约 20 个商品
- [拼多多选品分类](https://okdata.online/zh/apis/pinduoduo/categories/selection/list/)：$0.007/次 · 每页约 218 条结果
- [拼多多商品搜索](https://okdata.online/zh/apis/pinduoduo/products/search/)：$0.012/次 · 每页约 20 个商品
- [拼多多搜索联想词](https://okdata.online/zh/apis/pinduoduo/keywords/related/)：$0.007/次 · 每页约 20 条结果
- [拼多多热搜词](https://okdata.online/zh/apis/pinduoduo/trends/list/)：$0.007/次 · 每页约 20 条榜单
- [拼多多商品类目树](https://okdata.online/zh/apis/pinduoduo/categories/list/)：$0.007/次 · 每页约 588 条结果
- [拼多多类目商品](https://okdata.online/zh/apis/pinduoduo/categories/products/list/)：$0.012/次 · 每页约 20 个商品
- [拼多多首页推荐](https://okdata.online/zh/apis/pinduoduo/home/products/list/)：$0.022/次 · 每页约 20 个商品
- [拼多多商品评价](https://okdata.online/zh/apis/pinduoduo/products/reviews/list/)：$0.035/次 · 每页约 10 条评价
- [拼多多店铺详情](https://okdata.online/zh/apis/pinduoduo/shops/get/)：$0.012/次
- [拼多多店铺商品](https://okdata.online/zh/apis/pinduoduo/shops/products/list/)：$0.012/次 · 每页约 20 个商品
