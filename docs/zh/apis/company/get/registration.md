# 企业工商信息 API

> 按企业名称或统一社会信用代码查工商登记：信用代码、经营状态、企业类型、法定代表人、注册资本、成立和核准日期、登记机关、行业、注册地址和经营范围。

网页版：https://okdata.online/zh/apis/company/get/registration/

- **接口**：`GET /v1/company/get/registration`
- **ID**：`company.get.registration`
- **价格**：$0.028/次
- **返回**：一个 Company 对象（`data.item`）
- **状态**：预览
- **适合**：竞品监控

## 价格

每次调用 $0.028，返回一个结果。查 1,000 次共 $28.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `company` | string | 是 |  | 企业全称或 18 位统一社会信用代码。（例：`腾讯科技（深圳）有限公司`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Company](https://okdata.online/zh/docs/objects/company/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 统一社会信用代码。 |
| `name` | string | 企业名称。 |
| `former_names` | string[] | 曾用名。 |
| `english_name` | string \| null | 英文名（有登记的）。 |
| `status` | string \| null | 经营状态（登记原文）。 |
| `type` | string \| null | 企业类型。 |
| `legal_representative` | string \| null | 法定代表人。 |
| `registered_capital` | string \| null | 注册资本（登记原文）。 |
| `founded_at` | string \| null | 成立日期（ISO）。 |
| `term_end` | string \| null | 营业期限截止；长期为 null。 |
| `approved_at` | string \| null | 核准日期。 |
| `registration_authority` | string \| null | 登记机关。 |
| `registration_number` | string \| null | 注册号。 |
| `organization_code` | string \| null | 组织机构代码。 |
| `tax_number` | string \| null | 纳税人识别号。 |
| `industry` | string \| null | 所属行业。 |
| `province` | string \| null | 省份。 |
| `city` | string \| null | 城市。 |
| `district` | string \| null | 区县。 |
| `address` | string \| null | 注册地址。 |
| `business_scope` | string \| null | 经营范围。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/company/get/registration" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'company=腾讯科技（深圳）有限公司'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/company/get/registration",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"company": "腾讯科技（深圳）有限公司"},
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
const url = new URL('https://api.okdata.online/v1/company/get/registration');
url.searchParams.set('company', "腾讯科技（深圳）有限公司");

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
    "capability": "company.get.registration",
    "company": "腾讯科技（深圳）有限公司"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「企业工商信息」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "91440300MA5XXXXXXX",
      "name": "深圳市示例科技有限公司",
      "former_names": [],
      "english_name": null,
      "status": "存续",
      "type": "有限责任公司",
      "legal_representative": "张三",
      "registered_capital": "100万人民币",
      "founded_at": "2020-05-12T00:00:00+08:00",
      "term_end": null,
      "approved_at": "2024-03-01T00:00:00+08:00",
      "registration_authority": "深圳市市场监督管理局",
      "registration_number": "440301000000000",
      "organization_code": "MA5XXXXXX",
      "tax_number": "91440300MA5XXXXXXX",
      "industry": "软件和信息技术服务业",
      "province": "广东省",
      "city": "深圳市",
      "district": "南山区",
      "address": "深圳市南山区粤海街道示例路 1 号",
      "business_scope": "计算机软件开发；信息技术咨询服务。"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "company.get.registration",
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

### 企业工商信息接口多少钱？

每次调用 $0.028，返回一个结果。查 1,000 次共 $28.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要企业工商账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是企业工商上的公开数据，不会用到你自己的企业工商账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 企业工商不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 企业工商的其他接口

- [网站 ICP 备案查询](https://okdata.online/zh/apis/company/get/icp/)：$0.016/次
- [企业 App 备案查询](https://okdata.online/zh/apis/company/app_filings/list/)：$0.028/次 · 每页约 20 条结果
