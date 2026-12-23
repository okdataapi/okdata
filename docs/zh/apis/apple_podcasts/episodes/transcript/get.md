# Apple 播客单集转文字 API

> 按单集链接取 Apple 播客单集里说的话：全文和带时间的分段，由语音识别从节目自己发布的音频转写，附单集标题（title）、节目名（show）和时长秒数（duration_seconds）。按音频时长计费，每 10 分钟一份（不足 10 分钟按 10 分钟）。支持节目最近 200 集中的任一集，每集 3 小时以内；中文和英文都可以。同一集再次查询直接返回已转好的文字。

网页版：https://okdata.online/zh/apis/apple_podcasts/episodes/transcript/get/

- **接口**：`GET /v1/apple_podcasts/episodes/transcript/get`
- **ID**：`apple_podcasts.episodes.transcript.get`
- **价格**：每开始 10 分钟 $0.016 · 每次最多 $0.288
- **返回**：一个 Transcript 对象（`data.item`）
- **状态**：预览
- **适合**：视频转文字、内容调研

## 价格

每次调用 $0.016，返回一个结果。查 1,000 次共 $16.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `url` | string | 是 |  | 单集的 Apple 播客链接（分享 > 拷贝链接）：podcasts.apple.com/<国家>/podcast/<节目>/id<节目 ID>?i=<单集 ID>。（例：`https://podcasts.apple.com/us/podcast/npr-news-now/id121493675?i=1000804328690`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Transcript](https://okdata.online/zh/docs/objects/transcript/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `video_id` | string | 视频 ID。 |
| `lang` | string | 字幕语言。 |
| `segments` | Segment[] | 按时间排列的字幕段。 |
| `text` | string | 全部字幕拼成的纯文本。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/apple_podcasts/episodes/transcript/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://podcasts.apple.com/us/podcast/npr-news-now/id121493675?i=1000804328690'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/apple_podcasts/episodes/transcript/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://podcasts.apple.com/us/podcast/npr-news-now/id121493675?i=1000804328690"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["text"][:200])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/apple_podcasts/episodes/transcript/get');
url.searchParams.set('url', "https://podcasts.apple.com/us/podcast/npr-news-now/id121493675?i=1000804328690");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.text.slice(0, 200));
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "apple_podcasts.episodes.transcript.get",
    "url": "https://podcasts.apple.com/us/podcast/npr-news-now/id121493675?i=1000804328690"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Apple 播客单集转文字」把视频内容总结成五条要点。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "video_id": "1000804328690",
      "lang": "en",
      "segments": [
        {
          "start": 0,
          "end": 4.2,
          "text": "Here is what I pack for a two-night trip."
        }
      ],
      "text": "Welcome back. Today we talk about what to pack for a winter hike."
    }
  },
  "warnings": [],
  "meta": {
    "capability": "apple_podcasts.episodes.transcript.get",
    "result_status": "complete",
    "billing": {
      "amount": "0.016",
      "currency": "USD",
      "balance_after": "9.984"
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

### Apple 播客单集转文字接口多少钱？

每次调用 $0.016，返回一个结果。查 1,000 次共 $16.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 可以直接传分享链接吗？

可以。把链接放进 url 参数，okdata 会从中解析出 ID，短链接也行。

### 需要Apple 播客账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Apple 播客上的公开数据，不会用到你自己的Apple 播客账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Apple 播客不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。
