# 知乎直答 AI 回答 API

> 知乎直答对一个问题或关键词的 AI 回答：基于知乎和全网内容写成的回答正文（ai_overview，Markdown 格式）、它引用的来源（organic，带标题、链接和摘要；有引用时才有，正文里的 [n] 对应第 n 条），以及推荐的追问（related_searches）。

网页版：https://okdata.online/zh/apis/zhihu/ai_answers/get/

- **接口**：`GET /v1/zhihu/get/ai_answer`
- **ID**：`zhihu.get.ai_answer`
- **价格**：$0.012/次
- **返回**：一个 Serp 对象（`data.item`）
- **状态**：预览
- **适合**：内容调研、热点研究

## 价格

每次调用 $0.012，返回一个结果。查 1,000 次共 $12.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 关键词，和在平台搜索框里输入的一样。（例：`如何开始学习 Python`） |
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
curl -G "https://api.okdata.online/v1/zhihu/get/ai_answer" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=如何开始学习 Python'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/zhihu/get/ai_answer",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "如何开始学习 Python"},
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
const url = new URL('https://api.okdata.online/v1/zhihu/get/ai_answer');
url.searchParams.set('query', "如何开始学习 Python");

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
    "capability": "zhihu.get.ai_answer",
    "query": "如何开始学习 Python"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「知乎直答 AI 回答」查一下，总结返回的结果。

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
    "capability": "zhihu.get.ai_answer",
    "result_status": "complete",
    "billing": {
      "amount": "0.012",
      "currency": "USD",
      "balance_after": "9.988"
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

### 知乎直答 AI 回答接口多少钱？

每次调用 $0.012，返回一个结果。查 1,000 次共 $12.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要知乎账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是知乎上的公开数据，不会用到你自己的知乎账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 知乎不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 知乎的其他接口

- [知乎内容搜索](https://okdata.online/zh/apis/zhihu/posts/search/)：$0.0025/次 · 每页约 20 条帖子
- [知乎问题回答](https://okdata.online/zh/apis/zhihu/questions/answers/list/)：$0.0025/次 · 每页约 20 条帖子
- [知乎问题详情](https://okdata.online/zh/apis/zhihu/questions/get/)：$0.0025/次
- [知乎相关问题](https://okdata.online/zh/apis/zhihu/questions/related/list/)：$0.0025/次 · 每页约 5 条帖子
- [知乎回答详情](https://okdata.online/zh/apis/zhihu/answers/get/)：$0.0025/次
- [知乎回答评论](https://okdata.online/zh/apis/zhihu/answers/comments/list/)：$0.0025/次 · 每页约 10 条评论
- [知乎评论回复](https://okdata.online/zh/apis/zhihu/comments/replies/list/)：$0.0025/次 · 每页约 20 条评论
- [知乎文章详情](https://okdata.online/zh/apis/zhihu/articles/get/)：$0.0025/次
- [知乎专栏文章列表](https://okdata.online/zh/apis/zhihu/columns/articles/list/)：$0.0025/次 · 每页约 20 篇文章
- [知乎想法详情](https://okdata.online/zh/apis/zhihu/pins/get/)：$0.0025/次
- [知乎热榜](https://okdata.online/zh/apis/zhihu/trends/list/)：$0.0025/次 · 每页约 30 条榜单
- [知乎用户资料](https://okdata.online/zh/apis/zhihu/users/get/)：$0.0025/次
- [知乎用户搜索](https://okdata.online/zh/apis/zhihu/users/search/)：$0.0025/次 · 每页约 20 个账号
- [知乎用户回答](https://okdata.online/zh/apis/zhihu/users/answers/list/)：$0.0025/次 · 每页约 20 条帖子
- [知乎用户文章](https://okdata.online/zh/apis/zhihu/users/articles/list/)：$0.0025/次 · 每页约 20 篇文章
- [知乎用户想法](https://okdata.online/zh/apis/zhihu/users/pins/list/)：$0.0025/次 · 每页约 20 条帖子
- [知乎话题搜索](https://okdata.online/zh/apis/zhihu/topics/search/)：$0.0025/次 · 每页约 20 条结果
- [知乎搜索联想词](https://okdata.online/zh/apis/zhihu/keywords/related/)：$0.022/次 · 每页约 10 条结果
- [知乎用户提问](https://okdata.online/zh/apis/zhihu/users/questions/list/)：$0.06/次 · 每页约 20 条帖子
- [知乎用户专栏](https://okdata.online/zh/apis/zhihu/users/columns/list/)：$0.06/次 · 每页约 20 条结果
- [知乎用户收藏夹](https://okdata.online/zh/apis/zhihu/users/collections/list/)：$0.06/次 · 每页约 20 条结果
- [知乎收藏夹内容](https://okdata.online/zh/apis/zhihu/collections/items/list/)：$0.06/次 · 每页约 20 条帖子
- [知乎专栏搜索](https://okdata.online/zh/apis/zhihu/columns/search/)：$0.0025/次 · 每页约 20 条结果
- [知乎想法评论](https://okdata.online/zh/apis/zhihu/pins/comments/list/)：$0.0025/次 · 每页约 20 条评论
- [知乎问题评论](https://okdata.online/zh/apis/zhihu/questions/comments/list/)：$0.0025/次 · 每页约 10 条评论
- [知乎文章评论](https://okdata.online/zh/apis/zhihu/articles/comments/list/)：$0.0025/次 · 每页约 20 条评论
- [知乎视频搜索](https://okdata.online/zh/apis/zhihu/videos/search/)：$0.0025/次 · 每页约 20 条视频
- [知乎论文搜索](https://okdata.online/zh/apis/zhihu/papers/search/)：$0.0025/次 · 每页约 20 条帖子
- [知乎电子书搜索](https://okdata.online/zh/apis/zhihu/ebooks/search/)：$0.0025/次 · 每页约 20 条帖子
- [知乎盐选内容搜索](https://okdata.online/zh/apis/zhihu/paid_stories/search/)：$0.0025/次 · 每页约 20 条帖子
- [知乎文章的推荐阅读](https://okdata.online/zh/apis/zhihu/articles/related/)：$0.0025/次 · 每页约 12 篇文章
- [知乎搜索发现](https://okdata.online/zh/apis/zhihu/search_discoveries/list/)：$0.0025/次 · 每页约 12 条榜单
- [知乎用户被收录的文章](https://okdata.online/zh/apis/zhihu/users/included_articles/list/)：$0.0025/次 · 每页约 20 条帖子
- [知乎首页推荐](https://okdata.online/zh/apis/zhihu/home/posts/list/)：$0.0025/次 · 每页约 6 条帖子
- [知乎热搜（带热度）](https://okdata.online/zh/apis/zhihu/hot_searches/list/)：$0.022/次 · 每页约 30 条榜单
