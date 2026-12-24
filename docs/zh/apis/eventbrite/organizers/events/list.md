# Eventbrite 主办方的活动 API

> 某个 Eventbrite 主办方主页上的活动，一次最多 50 场：名称、开始时间（starts_at 为 UTC，当地日期、时间和时区在 ext）、场地名、是否线上、是否取消、是否售罄、是否免费、是否还有票和售票状态、主办方（host）和封面图。不提供结束时间和票价。

网页版：https://okdata.online/zh/apis/eventbrite/organizers/events/list/

- **接口**：`GET /v1/eventbrite/list/organizer_events`
- **ID**：`eventbrite.list.organizer_events`
- **价格**：$0.0035/次 · 每页约 50 条结果
- **返回**：一页约 50 条结果（`data.items`，Event 对象）
- **状态**：预览
- **适合**：竞品监控、内容调研

## 价格

每次调用 $0.0035，返回一页，约 50 条结果。抓 1,000 条结果大约要 20 次调用，合计 $0.07。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 主办方 ID，如 30058841244（eventbrite.com/o/ 链接末尾的数字，也是活动结果里的 host.id），或直接填链接。（例：`30058841244`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Event](https://okdata.online/zh/docs/objects/event/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 活动 ID，facebook.get.event 直接用它。 |
| `url` | string | 活动页面地址。 |
| `name` | string | 活动名称。 |
| `description` | string \| null | 主办方写的介绍；列表里没带时为 null。 |
| `starts_at` | string \| null | 开始时间，ISO 8601，UTC；平台只给日期时为 null（日期在 ext.start_date）。 |
| `ends_at` | string \| null | 结束时间，ISO 8601，UTC（活动写了结束时间的话）。 |
| `place_name` | string \| null | 举办地点，平台上写的场地名称。 |
| `address` | string \| null | 场地地址（有的话）。 |
| `city` | string \| null | 场地所在城市（有的话）。 |
| `online` | boolean \| null | 是否线上活动。 |
| `canceled` | boolean \| null | 主办方是否已取消。 |
| `host` | AccountRef \| null | 主办方：活动列出的第一个主办方。 |
| `going` | integer \| null | 要去的人数（有显示的话）。 |
| `interested` | integer \| null | 感兴趣的人数（有显示的话）。 |
| `responded` | integer \| null | 要去和感兴趣的人数合计，以活动页面的统计为准。 |
| `image_url` | string \| null | 活动封面图。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/eventbrite/list/organizer_events" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=30058841244'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/eventbrite/list/organizer_events",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "30058841244"},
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
const url = new URL('https://api.okdata.online/v1/eventbrite/list/organizer_events');
url.searchParams.set('id', "30058841244");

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
    "capability": "eventbrite.list.organizer_events",
    "id": "30058841244"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Eventbrite 主办方的活动」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "2004900000001",
        "url": "https://www.eventbrite.com/e/trail-kit-night-hike-tickets-2004900000001",
        "name": "Trail Kit night hike",
        "description": null,
        "starts_at": "2027-02-21T00:00:00Z",
        "ends_at": null,
        "place_name": "Bear Mountain State Park",
        "address": null,
        "city": null,
        "online": false,
        "canceled": false,
        "host": {
          "id": "30058840000",
          "username": null,
          "name": "Trail Kit Events",
          "avatar_url": null,
          "followers": null,
          "verified": null
        },
        "going": null,
        "interested": null,
        "responded": null,
        "image_url": "https://img.evbuc.com/example/trail-kit-night-hike.jpg"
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
    "capability": "eventbrite.list.organizer_events",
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

### Eventbrite 主办方的活动接口多少钱？

每次调用 $0.0035，返回一页，约 50 条结果。抓 1,000 条结果大约要 20 次调用，合计 $0.07。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0035 的调用。

### 需要Eventbrite账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Eventbrite上的公开数据，不会用到你自己的Eventbrite账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Eventbrite不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Eventbrite的其他接口

- [Eventbrite 城市热门主办方](https://okdata.online/zh/apis/eventbrite/organizers/trending/)：$0.035/次 · 每页约 8 个账号
- [Eventbrite 主办方主页](https://okdata.online/zh/apis/eventbrite/organizers/get/)：$0.005/次
