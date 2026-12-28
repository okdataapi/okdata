# 大众点评热门榜分区 API

> 同一个热门榜按区域拆开，一次返回：全部行政区（第一行是全部行政区合在一起），给 parent_id 时是某个区下面的商圈。每个选项的 ID 就是该区域的榜单，作为 id 传给 dianping.list.ranking_shops；ext 里有可传给 parent_id 的区域 ID，以及能否再往下分。

网页版：https://okdata.online/zh/apis/dianping/rankings/areas/list/

- **接口**：`GET /v1/dianping/list/ranking_areas`
- **ID**：`dianping.list.ranking_areas`
- **价格**：$0.007/次 · 每页约 10 条结果
- **返回**：一页约 10 条结果（`data.items`，SearchFilter 对象）
- **状态**：预览
- **适合**：竞品监控

## 价格

每次调用 $0.007，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $0.70。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 哪个榜：rank_key，或带 rankKey= 的榜单链接。（例：`5bbf3e2e3e28991f39078736bbf9647bf3fea9d10f7865e48494b1e037872f0d`） |
| `parent_id` | string | 否 |  | 某个区的区域 ID（能再往下分的行里的 ext.area_id），列出它下面的商圈；不填是各个行政区。（例：`-1`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [SearchFilter](https://okdata.online/zh/docs/objects/search_filter/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 传回去用的值：放进 filters 参数，或接口说明里写明的参数（如 city_id）。 |
| `label` | string | 平台上显示的名称。 |
| `group` | string \| null | 所属分组。 |
| `parent` | string \| null | 上一级选项，比如城市所在的省。 |
| `exclusive` | boolean \| null | 同一分组一次只能选一个。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/dianping/list/ranking_areas" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=5bbf3e2e3e28991f39078736bbf9647bf3fea9d10f7865e48494b1e037872f0d'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/dianping/list/ranking_areas",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "5bbf3e2e3e28991f39078736bbf9647bf3fea9d10f7865e48494b1e037872f0d"},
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
const url = new URL('https://api.okdata.online/v1/dianping/list/ranking_areas');
url.searchParams.set('id', "5bbf3e2e3e28991f39078736bbf9647bf3fea9d10f7865e48494b1e037872f0d");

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
    "capability": "dianping.list.ranking_areas",
    "id": "5bbf3e2e3e28991f39078736bbf9647bf3fea9d10f7865e48494b1e037872f0d"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「大众点评热门榜分区」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "2",
        "label": "北京",
        "group": "城市",
        "parent": null,
        "exclusive": true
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
    "capability": "dianping.list.ranking_areas",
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

### 大众点评热门榜分区接口多少钱？

每次调用 $0.007，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $0.70。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.007 的调用。

### 需要大众点评账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是大众点评上的公开数据，不会用到你自己的大众点评账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 大众点评不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 大众点评的其他接口

- [大众点评店铺详情](https://okdata.online/zh/apis/dianping/shops/get/)：$0.007/次
- [大众点评按店名找店铺](https://okdata.online/zh/apis/dianping/shops/search/)：$0.06/次 · 每页约 5 条结果
- [大众点评探店笔记](https://okdata.online/zh/apis/dianping/notes/get/)：$0.035/次
- [大众点评必吃榜](https://okdata.online/zh/apis/dianping/must_eat/shops/list/)：$0.06/次 · 每页约 157 条结果
- [大众点评必吃榜城市](https://okdata.online/zh/apis/dianping/must_eat/cities/list/)：$0.007/次 · 每页约 264 条结果
- [大众点评必玩榜](https://okdata.online/zh/apis/dianping/must_play/places/list/)：$0.06/次 · 每页约 101 条结果
- [大众点评必玩榜城市](https://okdata.online/zh/apis/dianping/must_play/cities/list/)：$0.007/次 · 每页约 230 条结果
- [大众点评必住榜](https://okdata.online/zh/apis/dianping/must_stay/hotels/list/)：$0.06/次 · 每页约 47 条结果
- [大众点评必住榜城市](https://okdata.online/zh/apis/dianping/must_stay/cities/list/)：$0.007/次 · 每页约 33 条结果
- [大众点评热门榜](https://okdata.online/zh/apis/dianping/rankings/shops/list/)：$0.06/次 · 每页约 18 条结果
