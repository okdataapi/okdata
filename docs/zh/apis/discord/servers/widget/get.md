# Discord 服务器公开挂件 API

> 按数字 ID 取一个服务器的公开挂件：名称、挂件的即时邀请链接和创建时间；ext 里有在线人数、公开语音频道，以及挂件列出的在线成员数（只有数字）。没开挂件的服务器返回 not_found。

网页版：https://okdata.online/zh/apis/discord/servers/widget/get/

- **接口**：`GET /v1/discord/get/server_widget`
- **ID**：`discord.get.server_widget`
- **价格**：$0.007/次
- **返回**：一个 Community 对象（`data.item`）
- **状态**：预览
- **适合**：竞品监控

## 价格

每次调用 $0.007，返回一个结果。查 1,000 次共 $7.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 服务器的数字 ID（17 到 20 位）；只能读管理员开了公开挂件的服务器。（例：`267624335836053506`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Community](https://okdata.online/zh/docs/objects/community/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | ID，可原样传给需要它的接口。 |
| `name` | string | 社区名称。 |
| `url` | string \| null | 社区链接。 |
| `description` | string \| null | 社区简介。 |
| `avatar_url` | string \| null | 社区图标。 |
| `nsfw` | boolean \| null | 是否标为成人内容。 |
| `created_at` | string \| null | 社区创建时间。 |
| `metrics` | CommunityMetrics | 抓取时的数据。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/discord/get/server_widget" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=267624335836053506'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/discord/get/server_widget",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "267624335836053506"},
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
const url = new URL('https://api.okdata.online/v1/discord/get/server_widget');
url.searchParams.set('id', "267624335836053506");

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
    "capability": "discord.get.server_widget",
    "id": "267624335836053506"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Discord 服务器公开挂件」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "662267976984297473",
      "name": "Midjourney",
      "url": "https://discord.gg/midjourney",
      "description": "The official server for Midjourney, a text-to-image AI where your imagination is the only limit.",
      "avatar_url": "https://cdn.discordapp.com/icons/662267976984297473/39128f6c9fc33f4c95a27d4c601ad7db.png",
      "nsfw": false,
      "created_at": "2020-01-02T12:16:30.057Z",
      "metrics": {
        "members": null
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "discord.get.server_widget",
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

### Discord 服务器公开挂件接口多少钱？

每次调用 $0.007，返回一个结果。查 1,000 次共 $7.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要Discord账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Discord上的公开数据，不会用到你自己的Discord账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Discord不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Discord的其他接口

- [Discord 服务器资料](https://okdata.online/zh/apis/discord/servers/get/)：$0.0025/次
- [Discord 公开服务器目录](https://okdata.online/zh/apis/discord/servers/directory/list/)：$0.0035/次 · 每页约 20 条结果
