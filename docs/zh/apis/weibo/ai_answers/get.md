# 微博智搜回答 API

> 微博智搜对一个问题或关键词的回答：基于近期微博写成的回答正文（ai_overview），以及它引用的微博（organic，带链接）。回答由微博生成，需要一些时间；尚未写完的回答会较短。

网页版：https://okdata.online/zh/apis/weibo/ai_answers/get/

- **接口**：`GET /v1/weibo/ai_answers/get`
- **ID**：`weibo.ai_answers.get`
- **价格**：$0.0025/次
- **返回**：一个 Serp 对象（`data.item`）
- **状态**：预览
- **适合**：热点研究、口碑分析

## 价格

每次调用 $0.0025，返回一个结果。查 1,000 次共 $2.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 一个问题或关键词，和在微博搜索里输入的一样。（例：`人工智能`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Serp](https://okdata.online/zh/docs/objects/serp/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `query` | string | 搜索词。 |
| `page` | integer | 第几页，从 1 开始。 |
| `total_results` | integer \| null | Google 自己估计的结果数。 |
| `organic` | SerpResult[] | 自然搜索结果，按页面顺序（通常最多 10 条）。 |
| `ads` | SerpAd[] | 页面上的付费结果；没有广告时为空。 |
| `ai_overview` | string \| null | AI 概览的文字（Google 随页面给出的话）；没有或另行加载时为 null。 |
| `related_questions` | string[] | 「其他人还问了」里的问题。 |
| `related_searches` | string[] | 页面底部的「相关搜索」。 |
| `knowledge_panel` | KnowledgePanel \| null | 知识面板：搜索词是 Google 认识的实体时才有，否则为 null。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/weibo/ai_answers/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=人工智能'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/weibo/ai_answers/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "人工智能"},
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
const url = new URL('https://api.okdata.online/v1/weibo/ai_answers/get');
url.searchParams.set('query', "人工智能");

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
    "capability": "weibo.ai_answers.get",
    "query": "人工智能"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「微博智搜回答」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "query": "best running shoes",
      "page": 1,
      "total_results": 115,
      "organic": [
        {
          "rank": 1,
          "title": "The 7 Best Running Shoes of 2026, Tested",
          "url": "https://www.example.com/best-running-shoes",
          "displayed_url": "https://www.example.com › guides",
          "source": "Example Running",
          "snippet": "We ran 400 miles in 30 pairs to find the best daily trainers, racers and stability shoes.",
          "date": null
        }
      ],
      "ads": [
        {
          "rank": 1,
          "position": "top",
          "title": "Compare Running Shoes | Free Returns",
          "url": "https://www.example-shop.com/running",
          "displayed_url": "www.example-shop.com/running",
          "snippet": "Shop 200+ running shoes from top brands. Free shipping over $50."
        }
      ],
      "ai_overview": "The best running shoe depends on your stride, terrain and workouts.",
      "related_questions": [
        "What are the best types of shoes to run in?"
      ],
      "related_searches": [
        "best running shoes for men"
      ],
      "knowledge_panel": {
        "title": "Tesla, Inc.",
        "type": "Automotive company",
        "description": "Tesla, Inc. is an American multinational automotive and clean energy company.",
        "website": "https://www.tesla.com",
        "image_url": null
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "weibo.ai_answers.get",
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

### 微博智搜回答接口多少钱？

每次调用 $0.0025，返回一个结果。查 1,000 次共 $2.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要微博账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是微博上的公开数据，不会用到你自己的微博账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 微博不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 微博的其他接口

- [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/)：$0.0025/次 · 每页约 10 条帖子
- [微博热搜](https://okdata.online/zh/apis/weibo/trends/list/)：$0.0025/次 · 每页约 50 条榜单
- [微博账号信息](https://okdata.online/zh/apis/weibo/users/get/)：$0.0025/次
- [微博详情](https://okdata.online/zh/apis/weibo/posts/get/)：$0.0025/次
- [微博评论](https://okdata.online/zh/apis/weibo/posts/comments/list/)：$0.0025/次 · 每页约 20 条评论
- [微博评论回复](https://okdata.online/zh/apis/weibo/comments/replies/list/)：$0.0025/次 · 每页约 20 条评论
- [微博用户微博](https://okdata.online/zh/apis/weibo/users/posts/list/)：$0.0025/次 · 每页约 20 条帖子
- [微博用户搜索](https://okdata.online/zh/apis/weibo/users/search/)：$0.0025/次 · 每页约 20 个账号
- [微博用户视频](https://okdata.online/zh/apis/weibo/users/videos/list/)：$0.0025/次 · 每页约 20 条视频
- [微博视频转文字](https://okdata.online/zh/apis/weibo/videos/transcript/get/)：$0.06/次
- [微博话题搜索](https://okdata.online/zh/apis/weibo/topics/search/)：$0.0025/次 · 每页约 20 条结果
- [微博转发列表](https://okdata.online/zh/apis/weibo/posts/reposts/list/)：$0.0025/次 · 每页约 20 条帖子
- [微博按时间段搜索](https://okdata.online/zh/apis/weibo/posts/timerange/search/)：$0.0025/次 · 每页约 10 条帖子
- [微博视频/图片文件地址](https://okdata.online/zh/apis/weibo/posts/media/get/)：$0.0025/次
- [微博分类热榜](https://okdata.online/zh/apis/weibo/hotspots/list/)：$0.0025/次 · 每页约 50 条榜单
- [微博账号内搜索](https://okdata.online/zh/apis/weibo/users/posts/search/)：$0.0025/次 · 每页约 48 条帖子
- [微博热门榜](https://okdata.online/zh/apis/weibo/posts/trending/)：$0.0025/次 · 每页约 20 条帖子
- [微博用户文章](https://okdata.online/zh/apis/weibo/users/articles/list/)：$0.0025/次 · 每页约 10 篇文章
- [微博用户的视频合集](https://okdata.online/zh/apis/weibo/users/collections/list/)：$0.0025/次 · 每页约 20 条结果
- [微博合集里的视频](https://okdata.online/zh/apis/weibo/collections/videos/list/)：$0.0025/次 · 每页约 20 条视频
- [微博首页推荐](https://okdata.online/zh/apis/weibo/home/posts/list/)：$0.0025/次 · 每页约 10 条帖子
- [微博精选视频](https://okdata.online/zh/apis/weibo/videos/featured/list/)：$0.0025/次 · 每页约 10 条帖子
- [微博相似搜索词](https://okdata.online/zh/apis/weibo/keywords/related/)：$0.0025/次 · 每页约 50 条结果
- [微博图片搜索](https://okdata.online/zh/apis/weibo/images/search/)：$0.0025/次 · 每页约 20 条结果
- [微博用户相册](https://okdata.online/zh/apis/weibo/users/photos/list/)：$0.0025/次 · 每页约 20 条结果
- [微博视频搜索](https://okdata.online/zh/apis/weibo/videos/search/)：$0.0025/次 · 每页约 10 条视频
- [微博视频频道](https://okdata.online/zh/apis/weibo/videos/channels/list/)：$0.007/次 · 每页约 95 条结果
- [微博视频频道的视频](https://okdata.online/zh/apis/weibo/channels/videos/list/)：$0.0025/次 · 每页约 20 条视频
- [微博用户的音频](https://okdata.online/zh/apis/weibo/users/audios/list/)：$0.0025/次 · 每页约 20 条帖子
- [微博账号的超话](https://okdata.online/zh/apis/weibo/users/super_topic/get/)：$0.0025/次
- [微博正在直播的直播间](https://okdata.online/zh/apis/weibo/live/rooms/list/)：$0.06/次 · 每页约 50 条结果
- [微博直播间](https://okdata.online/zh/apis/weibo/live/rooms/get/)：$0.035/次
- [微博头条文章](https://okdata.online/zh/apis/weibo/articles/get/)：$0.035/次
- [微博今日热搜](https://okdata.online/zh/apis/weibo/trends/today/list/)：$0.0025/次 · 每页约 50 条榜单
- [微博单条热搜记录](https://okdata.online/zh/apis/weibo/trends/get/)：$0.035/次
- [微博每日热搜简报](https://okdata.online/zh/apis/weibo/trends/briefs/list/)：$0.0025/次 · 每页约 20 条结果
- [微博话题数据](https://okdata.online/zh/apis/weibo/topics/get/)：$0.035/次
- [微博话题走势](https://okdata.online/zh/apis/weibo/topics/history/)：$0.06/次
- [微博关键词声量](https://okdata.online/zh/apis/weibo/keywords/metrics/)：$0.035/次
- [微博关键词走势](https://okdata.online/zh/apis/weibo/keywords/history/)：$0.06/次
- [微博智搜指数](https://okdata.online/zh/apis/weibo/ai_search/index/history/)：$0.012/次
- [微博智搜相关问题](https://okdata.online/zh/apis/weibo/questions/related/)：$0.0025/次 · 每页约 3 条结果
