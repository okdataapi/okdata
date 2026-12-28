# 爱奇艺国际版片库搜索 API

> 按片名或演员名搜爱奇艺国际版（iq.com）的片库，每页 10 部：片名、类型（剧集、电影、动漫等）、年份、海报、主演和导演；ext 里有上线日期、总集数和已上线集数，以及第一集的播放链接。

网页版：https://okdata.online/zh/apis/iqiyi/titles/search/

- **接口**：`GET /v1/iqiyi/search/titles`
- **ID**：`iqiyi.search.titles`
- **价格**：$0.0035/次 · 每页约 10 条结果
- **返回**：一页约 10 条结果（`data.items`，MediaTitle 对象）
- **状态**：预览
- **适合**：内容调研

## 价格

每次调用 $0.0035，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $0.35。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 关键词，和在平台搜索框里输入的一样。（例：`狂飙`） |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [MediaTitle](https://okdata.online/zh/docs/objects/media_title/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 数据库里的 ID：豆瓣条目 ID，或 IMDb 的 tt 开头 ID。其他条目接口直接用它。 |
| `url` | string | 条目页面地址。 |
| `title` | string | 片名，按所选语言（豆瓣为中文）。 |
| `original_title` | string \| null | 原名（有的话）。 |
| `type` | string \| null | 条目类型，数据库原文转成小写下划线：movie、tv_series、tv_episode、short 等。 |
| `year` | integer \| null | 上映年份（剧集为首播年份）。 |
| `rating` | number \| null | 平均评分，满分见 rating_max；评分人数太少时为 null。 |
| `rating_max` | number \| null | 评分满分（两者都是 10）。 |
| `rating_count` | integer \| null | 评分人数。 |
| `genres` | string[] \| null | 类型，数据库原文。 |
| `countries` | string[] \| null | 制片国家/地区，数据库原文。 |
| `runtime_minutes` | integer \| null | 片长（分钟）。 |
| `poster_url` | string \| null | 海报图片。 |
| `summary` | string \| null | 剧情简介。 |
| `directors` | string[] \| null | 导演（署名）。 |
| `cast` | string[] \| null | 主演（署名），按演职员表顺序。 |
| `rank` | integer \| null | 在榜单上的名次，从 1 开始；不是榜单时为 null。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/iqiyi/search/titles" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=狂飙'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/iqiyi/search/titles",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "狂飙"},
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
const url = new URL('https://api.okdata.online/v1/iqiyi/search/titles');
url.searchParams.set('query', "狂飙");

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
    "capability": "iqiyi.search.titles",
    "query": "狂飙"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「爱奇艺国际版片库搜索」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "2832146796149801",
        "url": "https://www.iqiyi.com/so/q_%E5%BF%83%E8%AF%89",
        "title": "心诉",
        "original_title": null,
        "type": "tv_series",
        "year": 2026,
        "rating": null,
        "rating_max": null,
        "rating_count": null,
        "genres": null,
        "countries": null,
        "runtime_minutes": null,
        "poster_url": "https://pic6.iqiyipic.com/image/example.jpg",
        "summary": null,
        "directors": null,
        "cast": [
          "王阳",
          "孙千"
        ],
        "rank": 1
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
    "capability": "iqiyi.search.titles",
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

### 爱奇艺国际版片库搜索接口多少钱？

每次调用 $0.0035，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $0.35。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0035 的调用。

### 需要爱奇艺账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是爱奇艺上的公开数据，不会用到你自己的爱奇艺账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 爱奇艺不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 爱奇艺的其他接口

- [爱奇艺视频搜索](https://okdata.online/zh/apis/iqiyi/videos/search/)：$0.0035/次 · 每页约 20 条视频
- [爱奇艺视频详情](https://okdata.online/zh/apis/iqiyi/videos/get/)：$0.0035/次
- [爱奇艺分类热榜](https://okdata.online/zh/apis/iqiyi/titles/trending/)：$0.045/次 · 每页约 20 条结果
- [爱奇艺热搜词](https://okdata.online/zh/apis/iqiyi/trends/list/)：$0.007/次 · 每页约 20 条榜单
- [爱奇艺搜索联想词](https://okdata.online/zh/apis/iqiyi/keywords/related/)：$0.007/次 · 每页约 20 条结果
- [爱奇艺片库筛选](https://okdata.online/zh/apis/iqiyi/titles/list/)：$0.095/次 · 每页约 48 条结果
- [爱奇艺剧集分集列表](https://okdata.online/zh/apis/iqiyi/titles/episodes/list/)：$0.0035/次 · 每页约 50 条帖子
