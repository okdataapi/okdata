# 公众号主体信息 API

> 按原始 ID 取公众号背后的主体：公司、机构或个人的名称、类型、登记证照号码和国家或地区，认证状态、认证类型和日期，公众号注册日期，以及授权过的第三方服务商。

网页版：https://okdata.online/zh/apis/wechat_mp/accounts/owner/get/

- **接口**：`GET /v1/wechat_mp/get/account_owner`
- **ID**：`wechat_mp.get.account_owner`
- **价格**：$0.19/次
- **返回**：一个 AccountOwner 对象（`data.item`）
- **状态**：预览
- **适合**：竞品监控

## 价格

每次调用 $0.19，返回一个结果。查 1,000 次共 $190.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 公众号原始 ID（gh_ 开头）；只知道名称时用 wechat.accounts.search 或 wechat_mp.accounts.search 找。（例：`gh_363b924965e9`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [AccountOwner](https://okdata.online/zh/docs/objects/account_owner/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `name` | string \| null | 主体名称：公司或机构全称，或个人姓名。 |
| `type` | string \| null | 主体类型。 |
| `registration_id` | string \| null | 注册号（统一社会信用代码、营业执照或组织机构代码）；未给出时为 null。 |
| `country` | string \| null | 国家或地区，平台原文。 |
| `verification` | string \| null | 账号认证状态。 |
| `verification_type` | string \| null | 认证类型，平台原文；未认证时为 null。 |
| `verified_at` | string \| null | 认证日期，写成 UTC 零点。 |
| `account_id` | string | 所查账号的 ID。 |
| `account_created_at` | string \| null | 账号注册日期，写成 UTC 零点。 |
| `authorized_services` | string[] \| null | 账号授权的第三方服务，平台原文。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/wechat_mp/get/account_owner" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=gh_363b924965e9'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/wechat_mp/get/account_owner",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "gh_363b924965e9"},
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
const url = new URL('https://api.okdata.online/v1/wechat_mp/get/account_owner');
url.searchParams.set('id', "gh_363b924965e9");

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
    "capability": "wechat_mp.get.account_owner",
    "id": "gh_363b924965e9"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「公众号主体信息」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "name": null,
      "type": null,
      "registration_id": null,
      "country": null,
      "verification": null,
      "verification_type": null,
      "verified_at": null,
      "account_id": null,
      "account_created_at": null,
      "authorized_services": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "wechat_mp.get.account_owner",
    "result_status": "complete",
    "billing": {
      "amount": "0.19",
      "currency": "USD",
      "balance_after": "9.81"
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

### 公众号主体信息接口多少钱？

每次调用 $0.19，返回一个结果。查 1,000 次共 $190.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要微信公众号账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是微信公众号上的公开数据，不会用到你自己的微信公众号账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 微信公众号不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 微信公众号的其他接口

- [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/)：$0.064/条 · 每次最多 $0.64
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/)：$0.022/次 · 每页约 10 篇文章
- [公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/)：$0.022/次
- [公众号资料](https://okdata.online/zh/apis/wechat_mp/accounts/get/)：$0.022/次
- [公众号文章评论](https://okdata.online/zh/apis/wechat_mp/articles/comments/list/)：$0.035/次 · 每页约 20 条评论
- [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/)：$0.035/次
- [公众号评论回复](https://okdata.online/zh/apis/wechat_mp/comments/replies/list/)：$0.035/次 · 每页约 3 条评论
- [互选公众号达人搜索](https://okdata.online/zh/apis/wechat_mp/huxuan/creators/search/)：$0.19/次 · 每页约 30 位达人
- [互选公众号达人详情](https://okdata.online/zh/apis/wechat_mp/huxuan/creators/get/)：$0.095/次
- [互选公众号文章](https://okdata.online/zh/apis/wechat_mp/huxuan/creators/articles/list/)：$0.19/次 · 每页约 20 篇文章
- [互选公众号文章详情](https://okdata.online/zh/apis/wechat_mp/huxuan/articles/get/)：$0.095/次
- [公众号文章详情（含阅读数）](https://okdata.online/zh/apis/wechat_mp/articles/full/get/)：$0.075/次
- [公众号热门文章榜](https://okdata.online/zh/apis/wechat_mp/articles/trending/)：$0.075/次 · 每页约 50 篇文章
- [公众号绑定的视频号](https://okdata.online/zh/apis/wechat_mp/accounts/channel/get/)：$0.38/次
- [公众号低粉爆文榜](https://okdata.online/zh/apis/wechat_mp/articles/breakouts/list/)：$0.075/次 · 每页约 50 条帖子
- [公众号10万+和原创爆文榜](https://okdata.online/zh/apis/wechat_mp/articles/top/list/)：$0.012/次 · 每页约 50 条帖子
- [公众号头条阅读增长榜](https://okdata.online/zh/apis/wechat_mp/accounts/trending/)：$0.012/次 · 每页约 20 个账号
- [公众号文章库检索](https://okdata.online/zh/apis/wechat_mp/articles/search/)：$0.009/次 · 每页约 20 篇文章
