# 文案违禁词检测 API

> 检测一段中文文案（帖子、广告或商品文案）里平台禁用或会限流的词，如极限词（最好、第一）、医疗承诺（根治）、退款诱导等：按出现顺序列出禁用词和敏感词。发小红书、抖音等之前先检一遍。

网页版：https://okdata.online/zh/apis/all/texts/check/

- **接口**：`GET /v1/all/texts/check`
- **ID**：`all.texts.check`
- **价格**：$0.028/次
- **返回**：一个 TextCheck 对象（`data.item`）
- **状态**：预览
- **适合**：内容调研

## 价格

每次调用 $0.028，返回一个结果。查 1,000 次共 $28.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `text` | string | 是 |  | 要检测的文案，最多 2000 字。（例：`这款面霜是全网最好用的，三天彻底根治痘痘`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [TextCheck](https://okdata.online/zh/docs/objects/text_check/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `text` | string | 送检的原文。 |
| `flagged` | boolean | 有任何禁用词或敏感词时为 true。 |
| `banned_words` | string[] | 平台明令禁用的词，按出现顺序。 |
| `sensitive_words` | string[] | 平台可能限流或审核的词，按出现顺序。 |
| `categories` | string[] | 检出的词类，中文原样（禁用词、敏感词）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/all/texts/check" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'text=这款面霜是全网最好用的，三天彻底根治痘痘'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/all/texts/check",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"text": "这款面霜是全网最好用的，三天彻底根治痘痘"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/all/texts/check');
url.searchParams.set('text', "这款面霜是全网最好用的，三天彻底根治痘痘");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "all.texts.check",
    "text": "这款面霜是全网最好用的，三天彻底根治痘痘"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「文案违禁词检测」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "text": "这款面霜是全网最好用的，三天彻底根治痘痘",
      "flagged": true,
      "banned_words": [
        "最好",
        "彻底",
        "根治"
      ],
      "sensitive_words": [
        "全网"
      ],
      "categories": [
        "禁用词",
        "敏感词"
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "all.texts.check",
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

### 文案违禁词检测接口多少钱？

每次调用 $0.028，返回一个结果。查 1,000 次共 $28.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要全网账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是全网上的公开数据，不会用到你自己的全网账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 全网不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 全网的其他接口

- [全网热榜](https://okdata.online/zh/apis/all/trends/list/)：$0.035/次 · 每页约 400 条榜单
- [城市实时天气](https://okdata.online/zh/apis/all/weather/get/)：$0.0025/次
- [城市 7 天天气预报](https://okdata.online/zh/apis/all/weather/forecast/)：$0.0025/次 · 每页约 7 条结果
- [城市逐小时天气](https://okdata.online/zh/apis/all/weather/hourly/)：$0.0025/次 · 每页约 25 条结果
- [上海黄金交易所金银价格](https://okdata.online/zh/apis/all/gold/prices/)：$0.0025/次 · 每页约 11 条结果
- [国际原油价格（WTI 或布伦特）](https://okdata.online/zh/apis/all/crude_oil/get/)：$0.0025/次
- [银行外汇牌价](https://okdata.online/zh/apis/all/exchange_rates/list/)：$0.0025/次 · 每页约 50 条结果
- [商品条码查询](https://okdata.online/zh/apis/all/barcodes/get/)：$0.007/次
- [城市机动车尾号限行](https://okdata.online/zh/apis/all/traffic_restrictions/list/)：$0.007/次 · 每页约 10 条结果
- [全网内容搜索](https://okdata.online/zh/apis/all/posts/search/)：$0.06/次 · 每页约 10 条帖子
