# 小红书商城商品评价概览 API

> 小红书商城商品的评价汇总：评价总数、商城展示的评分、各星级的评价数、好评数、差评数和带图评价数、回头客评价数（在 ext），以及概括评价的标签。好评、差评这几类的数量以商城展示为准，这次没展示的为 null。没有评价的商品，或 ID 对不上任何商品时，评价数为 0。

网页版：https://okdata.online/zh/apis/xiaohongshu/shop/products/review_summary/get/

- **接口**：`GET /v1/xiaohongshu/get/shop_product_review_summary`
- **ID**：`xiaohongshu.get.shop_product_review_summary`
- **价格**：$0.022/次
- **返回**：一个 ReviewSummary 对象（`data.item`）
- **状态**：预览
- **适合**：口碑分析、选品定价

## 价格

每次调用 $0.022，返回一个结果。查 1,000 次共 $22.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 商品 ID（24 位十六进制），来自商城商品搜索。（例：`6441fb9a6cd6140001acf7b4`） |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [ReviewSummary](https://okdata.online/zh/docs/objects/review_summary/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `product_id` | string | 商品 ID：1688 是商品（offer）ID，京东是 SKU ID，小红书是商品 ID。 |
| `url` | string \| null | 商品页面。 |
| `reviews` | integer \| null | 评价总数，以商城的统计为准。商城只给约数时（京东写“200万+”），取去掉加号后的数，即至少这么多。 |
| `rating` | number \| null | 平均分，满分见 rating_max。 |
| `rating_max` | number \| null | 满分。 |
| `positive` | integer \| null | 商城算作好评的评价数。 |
| `positive_rate` | number \| null | 好评率，0 到 1，以商城算出的为准。 |
| `negative` | integer \| null | 商城算作差评的评价数。 |
| `with_images` | integer \| null | 带图的评价数。 |
| `with_videos` | integer \| null | 带视频的评价数。 |
| `score_counts` | object \| null | 各分数的评价数，从 1 分到满分（商城给出时）。 |
| `tags` | object \| null | 商城概括评价用的标签，以及各有多少条评价带这个标签。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/get/shop_product_review_summary" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=6441fb9a6cd6140001acf7b4'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/xiaohongshu/get/shop_product_review_summary",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "6441fb9a6cd6140001acf7b4"},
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
const url = new URL('https://api.okdata.online/v1/xiaohongshu/get/shop_product_review_summary');
url.searchParams.set('id', "6441fb9a6cd6140001acf7b4");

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
    "capability": "xiaohongshu.get.shop_product_review_summary",
    "id": "6441fb9a6cd6140001acf7b4"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「小红书商城商品评价概览」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "product_id": "6441fb9a6cd6140001acf7b4",
      "url": "https://www.xiaohongshu.com/goods-detail/6441fb9a6cd6140001acf7b4",
      "reviews": 256,
      "rating": 4.5,
      "rating_max": 5,
      "positive": 245,
      "positive_rate": null,
      "negative": null,
      "with_images": 25,
      "with_videos": null,
      "score_counts": {
        "1": 0,
        "2": 0,
        "3": 0,
        "4": 15,
        "5": 241
      },
      "tags": {
        "很好用": 17,
        "质量不错": 9,
        "小巧便携": 7
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "xiaohongshu.get.shop_product_review_summary",
    "result_status": "complete",
    "billing": {
      "amount": "0.022",
      "currency": "USD",
      "balance_after": "9.978"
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

### 小红书商城商品评价概览接口多少钱？

每次调用 $0.022，返回一个结果。查 1,000 次共 $22.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要小红书账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是小红书上的公开数据，不会用到你自己的小红书账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 小红书不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 小红书的其他接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/)：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/)：$0.045/次
- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/)：$0.06/次 · 每页约 10 条评论
- [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/)：$0.022/次
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/)：$0.035/次 · 每页约 20 篇笔记
- [小红书热点话题](https://okdata.online/zh/apis/xiaohongshu/trends/list/)：$0.035/次 · 每页约 20 条榜单
- [小红书蒲公英达人搜索](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/search/)：$0.045/次 · 每页约 20 位达人
- [小红书蒲公英达人详情](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/get/)：$0.045/次
- [小红书商城商品搜索](https://okdata.online/zh/apis/xiaohongshu/shop/products/search/)：$0.022/次 · 每页约 20 个商品
- [小红书商城商品评价](https://okdata.online/zh/apis/xiaohongshu/shop/products/reviews/list/)：$0.022/次 · 每页约 20 条评价
- [小红书图片搜索](https://okdata.online/zh/apis/xiaohongshu/images/search/)：$0.022/次 · 每页约 20 条帖子
- [小红书评论回复](https://okdata.online/zh/apis/xiaohongshu/comments/replies/list/)：$0.035/次 · 每页约 5 条评论
- [小红书话题笔记](https://okdata.online/zh/apis/xiaohongshu/topics/notes/list/)：$0.035/次 · 每页约 10 篇笔记
- [小红书话题详情](https://okdata.online/zh/apis/xiaohongshu/topics/get/)：$0.022/次
- [小红书账号搜索](https://okdata.online/zh/apis/xiaohongshu/users/search/)：$0.035/次 · 每页约 20 个账号
- [小红书商城商品详情](https://okdata.online/zh/apis/xiaohongshu/shop/products/get/)：$0.022/次
- [小红书搜索联想词](https://okdata.online/zh/apis/xiaohongshu/keywords/related/)：$0.022/次 · 每页约 10 条结果
- [小红书视频笔记详情（视频地址）](https://okdata.online/zh/apis/xiaohongshu/videos/get/)：$0.06/次
- [小红书蒲公英关键词搜索指数](https://okdata.online/zh/apis/xiaohongshu/pgy/keywords/history/)：$0.045/次
- [小红书蒲公英关联词](https://okdata.online/zh/apis/xiaohongshu/pgy/keywords/related/)：$0.045/次 · 每页约 98 条结果
- [小红书蒲公英达人粉丝画像](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/audience/get/)：$0.045/次
- [小红书蒲公英达人数据表现](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/metrics/)：$0.045/次
- [小红书蒲公英达人笔记](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/notes/list/)：$0.075/次 · 每页约 8 篇笔记
- [小红书蒲公英达人粉丝趋势](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/followers/history/)：$0.045/次
- [小红书蒲公英相似达人](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/related/)：$0.045/次 · 每页约 4 位达人
- [小红书蒲公英内容广场热门笔记](https://okdata.online/zh/apis/xiaohongshu/pgy/notes/trending/)：$0.045/次 · 每页约 34 篇笔记
- [小红书蒲公英达人合作成本概览](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/costs/metrics/)：$0.045/次
- [小红书蒲公英达人粉丝概览](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/followers/metrics/)：$0.045/次
- [小红书蒲公英达人核心数据趋势](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/costs/history/)：$0.045/次
- [小红书蒲公英笔记数据](https://okdata.online/zh/apis/xiaohongshu/pgy/notes/get/)：$0.045/次
- [小红书低粉爆文榜](https://okdata.online/zh/apis/xiaohongshu/notes/breakouts/list/)：$0.016/次 · 每页约 50 条帖子
- [小红书视频转文字](https://okdata.online/zh/apis/xiaohongshu/videos/transcript/get/)：$0.095/次
- [小红书图文笔记图片取文字](https://okdata.online/zh/apis/xiaohongshu/notes/text/get/)：$0.075/次
- [小红书视频画面文字](https://okdata.online/zh/apis/xiaohongshu/videos/screen_text/get/)：$0.06/次
- [小红书图文笔记图片地址](https://okdata.online/zh/apis/xiaohongshu/notes/media/get/)：$0.06/次
- [小红书视频笔记文件地址](https://okdata.online/zh/apis/xiaohongshu/videos/media/get/)：$0.06/次
- [小红书首页推荐](https://okdata.online/zh/apis/xiaohongshu/home/notes/list/)：$0.022/次 · 每页约 20 篇笔记
- [小红书蒲公英直播带货博主](https://okdata.online/zh/apis/xiaohongshu/pgy/live_creators/search/)：$0.045/次 · 每页约 20 位达人
- [小红书问点点 AI 回答](https://okdata.online/zh/apis/xiaohongshu/ai_answers/get/)：$0.19/次
- [小红书热门账号榜](https://okdata.online/zh/apis/xiaohongshu/users/trending/)：$0.022/次 · 每页约 50 个账号
- [小红书创作灵感](https://okdata.online/zh/apis/xiaohongshu/inspirations/list/)：$0.022/次 · 每页约 30 条结果
- [小红书商城相关商品](https://okdata.online/zh/apis/xiaohongshu/shop/products/related/)：$0.022/次 · 每页约 20 个商品
- [小红书蒲公英笔记组件](https://okdata.online/zh/apis/xiaohongshu/pgy/notes/components/get/)：$0.045/次
- [小红书热搜榜](https://okdata.online/zh/apis/xiaohongshu/hot_searches/list/)：$0.012/次 · 每页约 20 条榜单
