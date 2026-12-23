# Instagram 音乐搜索 API

> 按关键词搜 Instagram 音乐库里的曲目，一页约 10 首：标题、歌手、时长、封面和音频文件地址（会过期），ext 里有是否含不雅内容和是否有歌词。instagram.list.audio_reels 直接用这个 ID。

网页版：https://okdata.online/zh/apis/instagram/music/search/

- **接口**：`GET /v1/instagram/search/music`
- **ID**：`instagram.search.music`
- **价格**：$0.005/次 · 每页约 10 条结果
- **返回**：一页约 10 条结果（`data.items`，Music 对象）
- **状态**：预览
- **适合**：热点研究、内容调研

## 价格

每次调用 $0.005，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $0.50。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 关键词，和在平台搜索框里输入的一样。（例：`love`） |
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
curl -G "https://api.okdata.online/v1/instagram/search/music" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=love'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/instagram/search/music",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "love"},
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
const url = new URL('https://api.okdata.online/v1/instagram/search/music');
url.searchParams.set('query', "love");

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
    "capability": "instagram.search.music",
    "query": "love"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Instagram 音乐搜索」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "7702032573224060979",
        "url": "https://www.douyin.com/music/7702032573224060979",
        "title": "思绪绕着你打转",
        "artist": "周杰伦",
        "album": null,
        "duration_seconds": 41,
        "cover_url": "https://p3-sign.douyinpic.com/cover.jpeg",
        "audio_url": "https://sf3-cdn-tos.douyinstatic.com/obj/music.mp3",
        "uses": 5,
        "original": false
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
    "capability": "instagram.search.music",
    "result_status": "complete",
    "billing": {
      "amount": "0.005",
      "currency": "USD",
      "balance_after": "9.995"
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

### Instagram 音乐搜索接口多少钱？

每次调用 $0.005，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $0.50。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.005 的调用。

### 需要Instagram账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Instagram上的公开数据，不会用到你自己的Instagram账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Instagram不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Instagram的其他接口

- [Instagram 账号信息](https://okdata.online/zh/apis/instagram/users/get/)：$0.005/次
- [Instagram 账号帖子](https://okdata.online/zh/apis/instagram/users/posts/list/)：$0.005/次 · 每页约 12 条帖子
- [Instagram 帖子详情](https://okdata.online/zh/apis/instagram/posts/get/)：$0.005/次
- [Instagram 帖子评论](https://okdata.online/zh/apis/instagram/posts/comments/list/)：$0.005/次 · 每页约 15 条评论
- [Instagram 评论回复](https://okdata.online/zh/apis/instagram/comments/replies/list/)：$0.005/次 · 每页约 15 条评论
- [Instagram 话题帖子](https://okdata.online/zh/apis/instagram/hashtags/posts/list/)：$0.005/次 · 每页约 10 条帖子
- [Instagram 视频字幕](https://okdata.online/zh/apis/instagram/posts/transcript/get/)：$0.005/次
- [Instagram 账号搜索](https://okdata.online/zh/apis/instagram/users/search/)：$0.0025/次 · 每页约 20 个账号
- [Instagram 帖子/Reel 文件地址](https://okdata.online/zh/apis/instagram/posts/media/get/)：$0.005/次
- [Instagram Reels 搜索](https://okdata.online/zh/apis/instagram/reels/search/)：$0.022/次 · 每页约 20 条帖子
- [Instagram 话题搜索](https://okdata.online/zh/apis/instagram/hashtags/search/)：$0.005/次 · 每页约 55 条结果
- [Instagram 地点帖子](https://okdata.online/zh/apis/instagram/locations/posts/list/)：$0.0025/次 · 每页约 12 条帖子
- [Instagram 地点详情](https://okdata.online/zh/apis/instagram/locations/get/)：$0.0025/次
- [Instagram 相似账号](https://okdata.online/zh/apis/instagram/users/related/)：$0.005/次 · 每页约 80 个账号
- [Instagram 账号快拍](https://okdata.online/zh/apis/instagram/users/stories/list/)：$0.005/次 · 每页约 10 条帖子
- [Instagram 账号被标记的帖子](https://okdata.online/zh/apis/instagram/users/tagged_posts/list/)：$0.005/次 · 每页约 20 条帖子
- [Instagram 同音乐 Reels](https://okdata.online/zh/apis/instagram/music/reels/list/)：$0.0025/次 · 每页约 12 条帖子
- [Instagram 推荐 Reels](https://okdata.online/zh/apis/instagram/reels/recommended/list/)：$0.0025/次 · 每页约 10 条帖子
- [Instagram 账号转发](https://okdata.online/zh/apis/instagram/users/reposts/list/)：$0.0025/次 · 每页约 12 条帖子
- [Instagram 精选快拍](https://okdata.online/zh/apis/instagram/users/highlights/list/)：$0.0035/次 · 每页约 10 条结果
- [Instagram 精选里的快拍](https://okdata.online/zh/apis/instagram/highlights/stories/list/)：$0.0025/次 · 每页约 10 条帖子
- [Instagram 国家下的城市](https://okdata.online/zh/apis/instagram/cities/list/)：$0.0025/次 · 每页约 96 条结果
- [Instagram 城市里的地点](https://okdata.online/zh/apis/instagram/cities/locations/list/)：$0.0025/次 · 每页约 96 条结果
- [Instagram 附近的地点](https://okdata.online/zh/apis/instagram/locations/related/)：$0.0025/次 · 每页约 20 条结果
- [Instagram 地点搜索](https://okdata.online/zh/apis/instagram/locations/search/)：$0.005/次 · 每页约 30 条结果
- [Instagram 探索页内容](https://okdata.online/zh/apis/instagram/explore/posts/list/)：$0.0025/次 · 每页约 12 条帖子
- [Instagram 账号互动数据](https://okdata.online/zh/apis/instagram/users/metrics/)：$0.0025/次
- [Instagram 帖子搜索](https://okdata.online/zh/apis/instagram/posts/search/)：$0.022/次 · 每页约 20 条帖子
