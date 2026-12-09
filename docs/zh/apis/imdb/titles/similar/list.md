# IMDb 相似推荐 API

> IMDb 为某条目推荐的相似影视：片名、类型、年份、评分和海报。

网页版：https://okdata.online/zh/apis/imdb/titles/similar/list/

- **接口**：`GET /v1/imdb/titles/similar/list`
- **ID**：`imdb.titles.similar.list`
- **价格**：$0.015/次 · 每页约 12 条结果
- **返回**：一页约 12 条结果（`data.items`，MediaTitle 对象）
- **状态**：预览
- **适合**：内容调研

## 价格

每次调用 $0.015，返回一页，约 12 条结果。抓 1,000 条结果大约要 84 次调用，合计 $1.26。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | IMDb 条目 ID（tt 开头），即 imdb.com/title/<id>/ 里那段。（例：`tt0111161`） |
| `lang` | string: en_US / fr_CA / fr_FR / de_DE / hi_IN / it_IT / pt_BR / es_ES / es_US / es_MX | 否 | `en_US` | 返回内容的语言和国家。 |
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
curl -G "https://api.okdata.online/v1/imdb/titles/similar/list" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=tt0111161'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/imdb/titles/similar/list",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "tt0111161"},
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
const url = new URL('https://api.okdata.online/v1/imdb/titles/similar/list');
url.searchParams.set('id', "tt0111161");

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
    "capability": "imdb.titles.similar.list",
    "id": "tt0111161"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「IMDb 相似推荐」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "tt0111161",
        "url": "https://www.imdb.com/title/tt0111161/",
        "title": "The Shawshank Redemption",
        "original_title": "The Shawshank Redemption",
        "type": "movie",
        "year": 1994,
        "rating": 9.3,
        "rating_max": 10,
        "rating_count": 3100000,
        "genres": [
          "Drama"
        ],
        "countries": [
          "United States"
        ],
        "runtime_minutes": 142,
        "poster_url": "https://m.media-amazon.com/images/M/poster.jpg",
        "summary": "Two imprisoned men bond over a number of years.",
        "directors": [
          "Frank Darabont"
        ],
        "cast": [
          "Tim Robbins",
          "Morgan Freeman"
        ],
        "rank": 1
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
    "capability": "imdb.titles.similar.list",
    "result_status": "complete",
    "billing": {
      "amount": "0.015",
      "currency": "USD",
      "balance_after": "9.985"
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

### IMDb 相似推荐接口多少钱？

每次调用 $0.015，返回一页，约 12 条结果。抓 1,000 条结果大约要 84 次调用，合计 $1.26。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.015 的调用。

### 需要IMDb账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是IMDb上的公开数据，不会用到你自己的IMDb账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### IMDb不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## IMDb的其他接口

- [IMDb 条目详情](https://okdata.online/zh/apis/imdb/titles/get/)：$0.015/次
- [IMDb 条目基本信息](https://okdata.online/zh/apis/imdb/titles/base/get/)：$0.015/次
- [IMDb 扩展详情](https://okdata.online/zh/apis/imdb/titles/extended/get/)：$0.015/次
- [IMDb 条目概览](https://okdata.online/zh/apis/imdb/titles/overview/get/)：$0.015/次
- [IMDb 主要演职员](https://okdata.online/zh/apis/imdb/titles/credits/get/)：$0.015/次
- [IMDb 剧情](https://okdata.online/zh/apis/imdb/titles/plot/get/)：$0.015/次
- [IMDb 「你知道吗」](https://okdata.online/zh/apis/imdb/titles/trivia/get/)：$0.015/次
- [IMDb 影评人评价摘要](https://okdata.online/zh/apis/imdb/titles/critics/get/)：$0.015/次
- [IMDb 奖项摘要](https://okdata.online/zh/apis/imdb/titles/awards/get/)：$0.015/次
- [IMDb 用户评论摘要](https://okdata.online/zh/apis/imdb/titles/user_reviews/get/)：$0.015/次
- [IMDb 票房](https://okdata.online/zh/apis/imdb/titles/box_office/get/)：$0.015/次
- [IMDb 上映预期](https://okdata.online/zh/apis/imdb/titles/release/get/)：$0.015/次
- [IMDb 出品国家](https://okdata.online/zh/apis/imdb/titles/countries/get/)：$0.015/次
- [IMDb 待补充信息](https://okdata.online/zh/apis/imdb/titles/contribution_questions/get/)：$0.015/次
- [IMDb Top 250 榜单](https://okdata.online/zh/apis/imdb/charts/titles/list/)：$0.015/次 · 每页约 250 条结果
- [IMDb 流媒体精选](https://okdata.online/zh/apis/imdb/streaming/titles/list/)：$0.015/次 · 每页约 20 条结果
- [IMDb 娱乐新闻](https://okdata.online/zh/apis/imdb/news/list/)：$0.015/次 · 每页约 20 条帖子
