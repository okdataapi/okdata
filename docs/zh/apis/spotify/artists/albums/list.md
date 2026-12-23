# Spotify 歌手专辑 API

> 按歌手链接列出其在 Spotify 上的作品，新的在前，每页 50 条：名称、链接、封面；ext 里有类型（专辑、单曲或合辑）、发行日期、曲目数和该歌手的作品总数。

网页版：https://okdata.online/zh/apis/spotify/artists/albums/list/

- **接口**：`GET /v1/spotify/list/artist_albums`
- **ID**：`spotify.list.artist_albums`
- **价格**：$0.0035/次 · 每页约 50 条结果
- **返回**：一页约 50 条结果（`data.items`，Music 对象）
- **状态**：预览
- **适合**：内容调研、竞品监控

## 价格

每次调用 $0.0035，返回一页，约 50 条结果。抓 1,000 条结果大约要 20 次调用，合计 $0.07。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `url` | string | 是 |  | 歌手的 Spotify 链接：https://open.spotify.com/artist/<id>。（例：`https://open.spotify.com/artist/06HL4z0CvFAxyc27GXpf02`） |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Music](https://okdata.online/zh/docs/objects/music/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 音乐 ID，douyin.music.get 直接用它。 |
| `url` | string \| null | 平台上的音乐页面。 |
| `title` | string | 标题，平台原文。 |
| `artist` | string \| null | 署名：歌手，或原声出自的账号。 |
| `album` | string \| null | 专辑（有的话）。 |
| `duration_seconds` | integer \| null | 时长（秒）。 |
| `cover_url` | string \| null | 封面图，链接几小时后失效。 |
| `audio_url` | string \| null | 音频文件地址，几小时后失效，请尽快下载。 |
| `uses` | integer \| null | 使用它的作品数，平台统计。 |
| `original` | boolean \| null | true：用户自己视频里的原声；false：正版曲库里的音乐。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/spotify/list/artist_albums" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://open.spotify.com/artist/06HL4z0CvFAxyc27GXpf02'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/spotify/list/artist_albums",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://open.spotify.com/artist/06HL4z0CvFAxyc27GXpf02"},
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
const url = new URL('https://api.okdata.online/v1/spotify/list/artist_albums');
url.searchParams.set('url', "https://open.spotify.com/artist/06HL4z0CvFAxyc27GXpf02");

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
    "capability": "spotify.list.artist_albums",
    "url": "https://open.spotify.com/artist/06HL4z0CvFAxyc27GXpf02"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Spotify 歌手专辑」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "0V3wPSX9ygBnCm8psDIegu",
        "url": "https://open.spotify.com/track/0V3wPSX9ygBnCm8psDIegu",
        "title": "Anti-Hero",
        "artist": "Taylor Swift",
        "album": "Midnights",
        "duration_seconds": 201,
        "cover_url": null,
        "audio_url": null,
        "uses": null,
        "original": null
      }
    ]
  },
  "page": {
    "next_cursor": "c1.k3Vq9TzR0bYw2LmXe8NdPa",
    "cursor_expires_at": "2026-11-12T08:00:00Z",
    "has_more": true,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "spotify.list.artist_albums",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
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

### Spotify 歌手专辑接口多少钱？

每次调用 $0.0035，返回一页，约 50 条结果。抓 1,000 条结果大约要 20 次调用，合计 $0.07。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0035 的调用。

### 需要Spotify账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Spotify上的公开数据，不会用到你自己的Spotify账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Spotify不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Spotify的其他接口

- [Spotify 歌曲搜索](https://okdata.online/zh/apis/spotify/tracks/search/)：$0.0035/次 · 每页约 20 条结果
- [Spotify 歌曲详情](https://okdata.online/zh/apis/spotify/tracks/get/)：$0.0035/次
- [Spotify 歌词](https://okdata.online/zh/apis/spotify/tracks/lyrics/get/)：$0.0025/次
- [Spotify 歌手资料](https://okdata.online/zh/apis/spotify/artists/get/)：$0.0035/次
- [Spotify 播客节目](https://okdata.online/zh/apis/spotify/shows/get/)：$0.0025/次
- [Spotify 播客单集](https://okdata.online/zh/apis/spotify/shows/episodes/list/)：$0.0025/次 · 每页约 50 条帖子
- [Spotify 专辑](https://okdata.online/zh/apis/spotify/albums/get/)：$0.0035/次
