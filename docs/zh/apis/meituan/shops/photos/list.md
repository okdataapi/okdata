# 美团店铺相册 API

> 美团某家店铺的相册，一次返回（每类最多显示 20 张）：原图和说明（通常是菜名）；ext 里有图片类别（菜品、环境、价目表、其他）和是否商家上传。相册多见于餐饮店。

网页版：https://okdata.online/zh/apis/meituan/shops/photos/list/

- **接口**：`GET /v1/meituan/list/shop_photos`
- **ID**：`meituan.list.shop_photos`
- **价格**：$0.035/次 · 每页约 72 条结果
- **返回**：一页约 72 条结果（`data.items`，ImageResult 对象）
- **状态**：预览
- **适合**：竞品监控、内容调研

## 价格

每次调用 $0.035，返回一页，约 72 条结果。抓 1,000 条结果大约要 14 次调用，合计 $0.49。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 否 |  | 美团店铺 ID。id 和 url 二选一。（例：`1948692`） |
| `url` | string | 否 |  | 分享链接或网页地址，会从中解析出 ID。（例：`https://www.meituan.com/shop/1948692`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

id 和 url 给一个就行。 
cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [ImageResult](https://okdata.online/zh/docs/objects/image_result/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `rank` | integer | 在列表里的位置，从 1 开始。 |
| `title` | string \| null | 图片标题或说明。 |
| `image_url` | string \| null | 原图地址（托管它的网站上）。 |
| `thumbnail_url` | string \| null | Google 的缩略图。 |
| `page_url` | string \| null | 图片所在网页。 |
| `source` | string \| null | 来源网站域名。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/meituan/list/shop_photos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1948692'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/meituan/list/shop_photos",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1948692"},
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
const url = new URL('https://api.okdata.online/v1/meituan/list/shop_photos');
url.searchParams.set('id', "1948692");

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
    "capability": "meituan.list.shop_photos",
    "id": "1948692"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「美团店铺相册」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "rank": 1,
        "title": "海胆刺身",
        "image_url": "https://img.meituan.net/msmerchant/example.jpg",
        "thumbnail_url": null,
        "page_url": "https://www.meituan.com/shop/1948692",
        "source": "meituan.com"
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
    "capability": "meituan.list.shop_photos",
    "result_status": "complete",
    "billing": {
      "amount": "0.035",
      "currency": "USD",
      "balance_after": "9.965"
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

### 美团店铺相册接口多少钱？

每次调用 $0.035，返回一页，约 72 条结果。抓 1,000 条结果大约要 14 次调用，合计 $0.49。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.035 的调用。

### 需要美团账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是美团上的公开数据，不会用到你自己的美团账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 美团不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 美团的其他接口

- [美团城市列表](https://okdata.online/zh/apis/meituan/cities/list/)：$0.009/次 · 每页约 1212 条结果
- [美团行政区和商圈](https://okdata.online/zh/apis/meituan/areas/list/)：$0.009/次 · 每页约 279 条结果
- [美团各区域美食店铺数](https://okdata.online/zh/apis/meituan/areas/food/list/)：$0.007/次 · 每页约 895 条结果
- [美团店铺详情](https://okdata.online/zh/apis/meituan/shops/get/)：$0.035/次
- [美团必吃榜](https://okdata.online/zh/apis/meituan/must_eat/shops/list/)：$0.06/次 · 每页约 85 条结果
- [美团必吃榜城市](https://okdata.online/zh/apis/meituan/must_eat/cities/list/)：$0.007/次 · 每页约 264 条结果
- [美团必玩榜](https://okdata.online/zh/apis/meituan/must_play/places/list/)：$0.06/次 · 每页约 56 条结果
- [美团必玩榜城市](https://okdata.online/zh/apis/meituan/must_play/cities/list/)：$0.007/次 · 每页约 230 条结果
