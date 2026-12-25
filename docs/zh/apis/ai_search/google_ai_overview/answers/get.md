# Google AI 概览 API

> Google 在一次搜索的结果上方展示的 AI 概览，每次现搜，可选国家和界面语言：完整概览在 ai_overview（Markdown），概览里链接的网站在 organic（标题、链接、站点）；ext 里有国家和读取时间。Google 只在部分搜索上展示概览，这次搜索没有概览时返回 not_found。用来看 Google 的 AI 回答里有没有、怎么提到一个品牌或产品（GEO）。一次约 1 到 2 分钟。没等到回答时，15 分钟内用同样的参数再调一次，会接着取这个回答，不重新提问。

网页版：https://okdata.online/zh/apis/ai_search/google_ai_overview/answers/get/

- **接口**：`GET /v1/ai_search/get/google_ai_overview`
- **ID**：`ai_search.get.google_ai_overview`
- **价格**：$0.0025/次
- **返回**：一个 Serp 对象（`data.item`）
- **状态**：预览
- **适合**：AI 搜索露出

## 价格

每次调用 $0.0025，返回一个结果。查 1,000 次共 $2.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 搜索词，和在 Google 里输入的一样（最多 2000 字）。（例：`best running shoes for beginners`） |
| `country` | string | 否 |  | 从哪个国家问，两位国家代码（us、gb、de、jp、br……，共 40 个国家）；不填为 us。不同国家看到的概览不一样。（例：`us`） |
| `language` | string | 否 |  | Google 界面语言：en（默认）、zh-cn、zh-tw、ja、ko、es、fr、de、it、pt、pt-br、nl、pl、ru、tr、ar、id、th、vi 或 hi。中文搜索用 zh-cn。（例：`en`） |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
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
curl -G "https://api.okdata.online/v1/ai_search/get/google_ai_overview" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=best running shoes for beginners'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/ai_search/get/google_ai_overview",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "best running shoes for beginners"},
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
const url = new URL('https://api.okdata.online/v1/ai_search/get/google_ai_overview');
url.searchParams.set('query', "best running shoes for beginners");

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
    "capability": "ai_search.get.google_ai_overview",
    "query": "best running shoes for beginners"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Google AI 概览」查一下，总结返回的结果。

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
    "capability": "ai_search.get.google_ai_overview",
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

### Google AI 概览接口多少钱？

每次调用 $0.0025，返回一个结果。查 1,000 次共 $2.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要AI 搜索账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是AI 搜索上的公开数据，不会用到你自己的AI 搜索账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### AI 搜索不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## AI 搜索的其他接口

- [豆包回答](https://okdata.online/zh/apis/ai_search/doubao/answers/get/)：$0.028/次
- [DeepSeek 回答](https://okdata.online/zh/apis/ai_search/deepseek/answers/get/)：$0.035/次
- [Kimi 回答](https://okdata.online/zh/apis/ai_search/kimi/answers/get/)：$0.028/次
- [元宝回答](https://okdata.online/zh/apis/ai_search/yuanbao/answers/get/)：$0.028/次
- [千问回答](https://okdata.online/zh/apis/ai_search/qwen/answers/get/)：$0.028/次
- [千问推荐商品](https://okdata.online/zh/apis/ai_search/qwen/products/list/)：$0.06/次
- [豆包推荐商品](https://okdata.online/zh/apis/ai_search/doubao/products/list/)：$0.06/次
- [百度 AI 回答](https://okdata.online/zh/apis/ai_search/baidu/answers/get/)：$0.028/次
- [ChatGPT 回答](https://okdata.online/zh/apis/ai_search/chatgpt/answers/get/)：$0.0025/次
- [Gemini 回答](https://okdata.online/zh/apis/ai_search/gemini/answers/get/)：$0.0025/次
- [Perplexity 回答](https://okdata.online/zh/apis/ai_search/perplexity/answers/get/)：$0.0025/次
- [Microsoft Copilot 回答](https://okdata.online/zh/apis/ai_search/copilot/answers/get/)：$0.0025/次
- [Google AI 模式回答](https://okdata.online/zh/apis/ai_search/google_ai_mode/answers/get/)：$0.0025/次
