# 网易云音乐歌曲百科 API

> 网易云音乐一首歌的“音乐百科”卡片，每行一条：红心数（第一行，数字在 ext.count）、曲风、推荐标签、语种、BPM、获奖成就、用过它的影视节目，然后是相似歌曲和相关歌单。每行带名称（title）、内容（text，列表在 ext.values）和所属分组（source）。有哪些条目因歌而异。

网页版：https://okdata.online/zh/apis/netease_music/songs/facts/list/

- **接口**：`GET /v1/netease_music/list/song_facts`
- **ID**：`netease_music.list.song_facts`
- **价格**：$0.035/次 · 每页约 12 条结果
- **返回**：一页约 12 条结果（`data.items`，Snippet 对象）
- **状态**：预览
- **适合**：内容调研、热点研究

## 价格

每次调用 $0.035，返回一页，约 12 条结果。抓 1,000 条结果大约要 84 次调用，合计 $2.94。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 歌曲 ID，如 186016，或歌曲链接（music.163.com/song?id=186016）。（例：`186016`） |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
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
curl -G "https://api.okdata.online/v1/netease_music/list/song_facts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=186016'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/netease_music/list/song_facts",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "186016"},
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
const url = new URL('https://api.okdata.online/v1/netease_music/list/song_facts');
url.searchParams.set('id', "186016");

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
    "capability": "netease_music.list.song_facts",
    "id": "186016"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「网易云音乐歌曲百科」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "rank": 1,
        "title": "DeepSeek包揽全球调用量前三",
        "text": "DeepSeek包揽全球调用量前三",
        "source": null,
        "date": "2026-12-22"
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
    "capability": "netease_music.list.song_facts",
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

### 网易云音乐歌曲百科接口多少钱？

每次调用 $0.035，返回一页，约 12 条结果。抓 1,000 条结果大约要 84 次调用，合计 $2.94。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.035 的调用。

### 需要网易云音乐账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是网易云音乐上的公开数据，不会用到你自己的网易云音乐账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 网易云音乐不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 网易云音乐的其他接口

- [网易云音乐榜单](https://okdata.online/zh/apis/netease_music/charts/list/)：$0.0025/次 · 每页约 20 条结果
- [网易云音乐随机热评](https://okdata.online/zh/apis/netease_music/hot_comments/random/)：$0.0025/次
- [网易云音乐歌曲详情](https://okdata.online/zh/apis/netease_music/songs/get/)：$0.035/次
- [网易云音乐榜单目录](https://okdata.online/zh/apis/netease_music/charts/directory/list/)：$0.06/次 · 每页约 70 条结果
- [网易云音乐新歌速递](https://okdata.online/zh/apis/netease_music/songs/new/list/)：$0.028/次 · 每页约 100 条结果
- [网易云音乐热门歌手](https://okdata.online/zh/apis/netease_music/artists/trending/)：$0.06/次 · 每页约 20 个账号
- [网易云音乐歌手榜](https://okdata.online/zh/apis/netease_music/artists/chart/list/)：$0.06/次 · 每页约 100 个账号
