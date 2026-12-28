# 企业 App 备案查询 API

> 按企业全称查一家国内企业在公开应用商店上架的 App 及每个 App 的 ICP 备案号，一次最多 20 个：App 名称（site_name）、备案号（icp_number，商店上写了才有）和备案主体（owner），domain 为空；ext 里有包名、在商店上架的公司、备案主体是否与所查企业不同、App 最近更新时间（不是备案日期）和主体备案号。子公司名下的 App 要用子公司全称查。在 brand 里填最多 5 个品牌或 App 名可以找到更多：只填企业全称时，约一半企业能找到其主要 App。查不到时会给出名称相近的企业供换名再查；查不到不代表没有备案。不含备案日期和小程序。每次查询几秒到一分多钟不等。

网页版：https://okdata.online/zh/apis/company/app_filings/list/

- **接口**：`GET /v1/company/list/app_filings`
- **ID**：`company.list.app_filings`
- **价格**：$0.028/次 · 每页约 20 条结果
- **返回**：一页约 20 条结果（`data.items`，IcpRecord 对象）
- **状态**：预览
- **适合**：竞品监控

## 价格

每次调用 $0.028，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $1.40。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `company` | string | 是 |  | 企业全称（中文，与营业执照一致），4 到 60 个字符；简称、集团名和英文名查不到。（例：`杭州网易云音乐科技有限公司`） |
| `brand` | string | 否 |  | 最多 5 个品牌或 App 名，用逗号分隔，每个最多 30 个字符，如 微信,QQ：能找到更多 App。（例：`网易云音乐`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [IcpRecord](https://okdata.online/zh/docs/objects/icp_record/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `domain` | string | 查询的域名；App 的备案为空（包名在 ext 里）。 |
| `icp_number` | string \| null | 备案号。 |
| `site_name` | string \| null | 网站或 App 名称。 |
| `owner` | string \| null | 主办单位名称。 |
| `owner_type` | string \| null | 主办单位性质：企业、个人、事业单位等。 |
| `approved_at` | string \| null | 审核通过时间（ISO）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/company/list/app_filings" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'company=杭州网易云音乐科技有限公司'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/company/list/app_filings",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"company": "杭州网易云音乐科技有限公司"},
    timeout=160,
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
const url = new URL('https://api.okdata.online/v1/company/list/app_filings');
url.searchParams.set('company', "杭州网易云音乐科技有限公司");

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
    "capability": "company.list.app_filings",
    "company": "杭州网易云音乐科技有限公司"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「企业 App 备案查询」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "domain": "",
        "icp_number": "浙ICP备15006616号-14A",
        "site_name": "网易云音乐",
        "owner": "杭州乐读科技有限公司",
        "owner_type": null,
        "approved_at": null,
        "ext": {
          "package_name": "com.netease.cloudmusic",
          "publisher": "杭州乐读科技有限公司",
          "filer_differs": true,
          "app_updated_at": "2026-12-28T10:04:40.000Z",
          "main_number": "浙ICP备15006616号"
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
    "capability": "company.list.app_filings",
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

### 企业 App 备案查询接口多少钱？

每次调用 $0.028，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $1.40。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.028 的调用。

### 需要企业工商账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是企业工商上的公开数据，不会用到你自己的企业工商账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 企业工商不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 企业工商的其他接口

- [企业工商信息](https://okdata.online/zh/apis/company/get/registration/)：$0.028/次
- [网站 ICP 备案查询](https://okdata.online/zh/apis/company/get/icp/)：$0.016/次
