# 网易云音乐随机热评 API

> 随机一条网易云音乐高赞热评（每 15 分钟换一条）：评论内容和所在歌曲（个别是歌手，以来源给出的为准）。不带评论者、点赞数和链接。榜单见 netease_music.charts.list。

网页版：https://okdata.online/zh/apis/netease_music/hot_comments/random/

- **接口**：`GET /v1/netease_music/get/random_hot_comment`
- **ID**：`netease_music.get.random_hot_comment`
- **价格**：$0.0025/次
- **返回**：一个 Snippet 对象（`data.item`）
- **状态**：预览
- **适合**：内容调研

## 价格

每次调用 $0.0025，返回一个结果。查 1,000 次共 $2.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Snippet](https://okdata.online/zh/docs/objects/snippet/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `rank` | integer \| null | 在列表里的位置，从 1 开始；单条文本为 null。 |
| `title` | string \| null | 标题（有的话）。 |
| `text` | string | 正文。 |
| `source` | string \| null | 文本的出处，按来源的写法：比如热评所在的歌曲。 |
| `date` | string \| null | 文本对应的日期，YYYY-MM-DD（有的话）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl "https://api.okdata.online/v1/netease_music/get/random_hot_comment" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/netease_music/get/random_hot_comment",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/netease_music/get/random_hot_comment');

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
    "capability": "netease_music.get.random_hot_comment"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「网易云音乐随机热评」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "rank": 1,
      "title": "DeepSeek包揽全球调用量前三",
      "text": "DeepSeek包揽全球调用量前三",
      "source": null,
      "date": "2026-12-22"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "netease_music.get.random_hot_comment",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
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

### 网易云音乐随机热评接口多少钱？

每次调用 $0.0025，返回一个结果。查 1,000 次共 $2.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要网易云音乐账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是网易云音乐上的公开数据，不会用到你自己的网易云音乐账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 网易云音乐不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 网易云音乐的其他接口

- [网易云音乐榜单](https://okdata.online/zh/apis/netease_music/charts/list/)：$0.0025/次 · 每页约 20 条结果
- [网易云音乐歌曲详情](https://okdata.online/zh/apis/netease_music/songs/get/)：$0.035/次
- [网易云音乐歌曲百科](https://okdata.online/zh/apis/netease_music/songs/facts/list/)：$0.035/次 · 每页约 12 条结果
- [网易云音乐榜单目录](https://okdata.online/zh/apis/netease_music/charts/directory/list/)：$0.06/次 · 每页约 70 条结果
- [网易云音乐新歌速递](https://okdata.online/zh/apis/netease_music/songs/new/list/)：$0.028/次 · 每页约 100 条结果
- [网易云音乐热门歌手](https://okdata.online/zh/apis/netease_music/artists/trending/)：$0.06/次 · 每页约 20 个账号
- [网易云音乐歌手榜](https://okdata.online/zh/apis/netease_music/artists/chart/list/)：$0.06/次 · 每页约 100 个账号
