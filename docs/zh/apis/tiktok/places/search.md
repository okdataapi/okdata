# TikTok 地点搜索 API

> 按名称搜 TikTok 视频可以标注的地点：城市、街区、地标、酒店、餐厅和店铺，每页约 20 个。每个地点有名称、类型、地址、经纬度，TikTok 显示评分的还有评分和评价数，ext 里有标注了这个地点的视频数。

网页版：https://okdata.online/zh/apis/tiktok/places/search/

- **接口**：`GET /v1/tiktok/search/places`
- **ID**：`tiktok.search.places`
- **价格**：$0.0025/次 · 每页约 20 条结果
- **返回**：一页约 20 条结果（`data.items`，Place 对象）
- **状态**：预览
- **适合**：内容调研、热点研究

## 价格

每次调用 $0.0025，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $0.125。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 关键词，和在平台搜索框里输入的一样。（例：`Paris`） |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Place](https://okdata.online/zh/docs/objects/place/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 地点在平台上的 ID（Google 地图上是 Google 的地点 ID）。 |
| `name` | string | 商户名称。 |
| `url` | string \| null | 平台上的地点页。 |
| `category` | string \| null | 主类别，平台原文。 |
| `categories` | string[] \| null | 所有类别。 |
| `address` | string \| null | 地址。 |
| `phone` | string \| null | 商户电话。 |
| `website` | string \| null | 商户官网。 |
| `rating` | number \| null | 平均星级，1 到 5。 |
| `reviews` | integer \| null | 评价数。 |
| `price_level` | string \| null | 价位（如「$$」），平台显示的话。 |
| `latitude` | number \| null | 纬度。 |
| `longitude` | number \| null | 经度。 |
| `hours` | object \| null | 按星期的营业时间，Google 原文。 |
| `open_state` | string \| null | 抓取时是否营业，Google 原文。 |
| `description` | string \| null | 平台对该地点的简介。 |
| `thumbnail_url` | string \| null | 照片。 |
| `rank` | integer \| null | 在结果里的位置，从 1 开始。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/tiktok/search/places" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=Paris'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/tiktok/search/places",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "Paris"},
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
const url = new URL('https://api.okdata.online/v1/tiktok/search/places');
url.searchParams.set('query', "Paris");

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
    "capability": "tiktok.search.places",
    "query": "Paris"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「TikTok 地点搜索」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "ChIJTWZhRFW1RIYRrdGa7DPzT7w",
        "name": "Mozart's Coffee Roasters",
        "url": "https://www.google.com/maps/place/?q=place_id:ChIJTWZhRFW1RIYRrdGa7DPzT7w",
        "category": "Coffee shop",
        "categories": [
          "Coffee shop",
          "Espresso bar"
        ],
        "address": "3825 Lake Austin Blvd, Austin, TX 78703",
        "phone": "+15124772900",
        "website": "https://mozartscoffee.com/",
        "rating": 4.5,
        "reviews": 11042,
        "price_level": null,
        "latitude": 30.2954696,
        "longitude": -97.7839512,
        "hours": {
          "monday": "7 AM–12 AM"
        },
        "open_state": "Open · Closes 12 AM",
        "description": "Lakeside coffee and desserts, beans roasted on site.",
        "thumbnail_url": null,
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
    "capability": "tiktok.search.places",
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

### TikTok 地点搜索接口多少钱？

每次调用 $0.0025，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $0.125。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0025 的调用。

### 需要TikTok账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是TikTok上的公开数据，不会用到你自己的TikTok账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### TikTok不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## TikTok的其他接口

- [TikTok 视频搜索](https://okdata.online/zh/apis/tiktok/videos/search/)：$0.0025/次 · 每页约 30 条视频
- [TikTok 视频详情](https://okdata.online/zh/apis/tiktok/videos/get/)：$0.0025/次
- [TikTok 视频评论](https://okdata.online/zh/apis/tiktok/videos/comments/list/)：$0.0025/次 · 每页约 50 条评论
- [TikTok 账号信息](https://okdata.online/zh/apis/tiktok/users/get/)：$0.0025/次
- [TikTok 广告库搜索](https://okdata.online/zh/apis/tiktok/ads/search/)：$0.005/次 · 每页约 12 条广告
- [TikTok 创意中心热门广告](https://okdata.online/zh/apis/tiktok/creative_center/ads/search/)：$0.0025/次 · 每页约 20 条广告
- [TikTok Shop 商品搜索](https://okdata.online/zh/apis/tiktok/shop/products/search/)：$0.005/次 · 每页约 30 个商品
- [TikTok Shop 商品详情](https://okdata.online/zh/apis/tiktok/shop/products/get/)：$0.005/次
- [TikTok Shop 商品评价](https://okdata.online/zh/apis/tiktok/shop/products/reviews/list/)：$0.005/次 · 每页约 20 条评价
- [TikTok 视频字幕](https://okdata.online/zh/apis/tiktok/videos/transcript/get/)：$0.0025/次
- [TikTok 评论回复](https://okdata.online/zh/apis/tiktok/comments/replies/list/)：$0.0025/次 · 每页约 20 条评论
- [TikTok 账号搜索](https://okdata.online/zh/apis/tiktok/users/search/)：$0.0025/次 · 每页约 30 个账号
- [TikTok 账号作品](https://okdata.online/zh/apis/tiktok/users/videos/list/)：$0.0025/次 · 每页约 10 条视频
- [TikTok 创意中心热门广告详情](https://okdata.online/zh/apis/tiktok/creative_center/ads/get/)：$0.0025/次
- [TikTok Shop 店铺商品](https://okdata.online/zh/apis/tiktok/shop/sellers/products/list/)：$0.0025/次 · 每页约 20 个商品
- [TikTok Shop 店铺链接转店铺 ID](https://okdata.online/zh/apis/tiktok/shop/sellers/resolve/)：$0.0025/次
- [TikTok 话题作品](https://okdata.online/zh/apis/tiktok/hashtags/videos/list/)：$0.0035/次 · 每页约 20 条视频
- [TikTok 话题详情](https://okdata.online/zh/apis/tiktok/hashtags/get/)：$0.0025/次
- [TikTok 账号转发](https://okdata.online/zh/apis/tiktok/users/reposts/list/)：$0.0025/次 · 每页约 30 条帖子
- [TikTok 账号合集](https://okdata.online/zh/apis/tiktok/users/playlists/list/)：$0.0025/次 · 每页约 30 条结果
- [TikTok 合集视频](https://okdata.online/zh/apis/tiktok/playlists/videos/list/)：$0.0025/次 · 每页约 30 条视频
- [TikTok 直播搜索](https://okdata.online/zh/apis/tiktok/live/rooms/search/)：$0.0025/次 · 每页约 20 条结果
- [TikTok 图文搜索](https://okdata.online/zh/apis/tiktok/image_posts/search/)：$0.0025/次 · 每页约 20 条帖子
- [TikTok 相似账号](https://okdata.online/zh/apis/tiktok/users/related/)：$0.0025/次 · 每页约 30 个账号
- [TikTok 搜索联想词](https://okdata.online/zh/apis/tiktok/suggestions/list/)：$0.0025/次 · 每页约 10 条榜单
- [TikTok Shop 带货达人](https://okdata.online/zh/apis/tiktok/shop/creators/get/)：$0.0025/次
- [TikTok 探索页视频](https://okdata.online/zh/apis/tiktok/explore/videos/list/)：$0.0025/次 · 每页约 16 条视频
- [TikTok 账号开播状态](https://okdata.online/zh/apis/tiktok/live/users/get/)：$0.0025/次
- [TikTok 直播间商品](https://okdata.online/zh/apis/tiktok/live/rooms/products/list/)：$0.0025/次 · 每页约 15 个商品
- [TikTok 直播带货榜](https://okdata.online/zh/apis/tiktok/live/streamers/trending/)：$0.0025/次 · 每页约 99 条结果
- [TikTok Shop 热卖榜](https://okdata.online/zh/apis/tiktok/shop/products/trending/)：$0.0025/次 · 每页约 20 个商品
- [TikTok Shop 类目](https://okdata.online/zh/apis/tiktok/shop/categories/list/)：$0.0025/次 · 每页约 300 条结果
- [TikTok Shop 类目商品](https://okdata.online/zh/apis/tiktok/shop/categories/products/list/)：$0.0025/次 · 每页约 15 个商品
- [TikTok 视频语音转文字](https://okdata.online/zh/apis/tiktok/videos/asr/get/)：$0.06/次
- [TikTok 视频文件地址](https://okdata.online/zh/apis/tiktok/videos/media/get/)：$0.0025/次
- [TikTok 趋势话题榜](https://okdata.online/zh/apis/tiktok/trends/hashtags/list/)：$0.0025/次 · 每页约 50 条榜单
- [TikTok 趋势话题榜往期](https://okdata.online/zh/apis/tiktok/trends/hashtags/history/)：$0.0025/次 · 每页约 150 条榜单
- [TikTok 音乐榜](https://okdata.online/zh/apis/tiktok/trends/music/list/)：$0.0025/次 · 每页约 10 条结果
- [TikTok 话题搜索](https://okdata.online/zh/apis/tiktok/hashtags/search/)：$0.0025/次 · 每页约 20 条结果
- [TikTok 音乐搜索](https://okdata.online/zh/apis/tiktok/music/search/)：$0.0025/次 · 每页约 30 条结果
- [TikTok 音乐详情](https://okdata.online/zh/apis/tiktok/music/get/)：$0.0025/次
- [TikTok 同款音乐视频](https://okdata.online/zh/apis/tiktok/music/videos/list/)：$0.0025/次 · 每页约 15 条视频
- [TikTok 趋势搜索词](https://okdata.online/zh/apis/tiktok/trends/keywords/list/)：$0.0025/次 · 每页约 100 条榜单
- [TikTok 广告库广告详情](https://okdata.online/zh/apis/tiktok/ads/get/)：$0.005/次
- [TikTok 热门推荐](https://okdata.online/zh/apis/tiktok/videos/trending/)：$0.005/次 · 每页约 15 条视频
- [TikTok 视频逐日数据](https://okdata.online/zh/apis/tiktok/videos/metrics/)：$0.0025/次
- [TikTok 视频刷量检测](https://okdata.online/zh/apis/tiktok/videos/fake_views/get/)：$0.022/次
- [TikTok 账号涨粉节点](https://okdata.online/zh/apis/tiktok/users/milestones/get/)：$0.0025/次
- [TikTok 热门视频榜（美国）](https://okdata.online/zh/apis/tiktok/creative_center/videos/trending/)：$0.0025/次 · 每页约 50 条视频
- [TikTok 趋势话题详情](https://okdata.online/zh/apis/tiktok/trends/hashtags/metrics/)：$0.0025/次
- [TikTok 分类推荐直播间](https://okdata.online/zh/apis/tiktok/live/rooms/recommended/)：$0.0025/次 · 每页约 12 条结果
- [TikTok Shop 搜索联想词](https://okdata.online/zh/apis/tiktok/shop/suggestions/list/)：$0.0025/次 · 每页约 20 条榜单
- [TikTok 热门广告逐秒分析](https://okdata.online/zh/apis/tiktok/creative_center/ads/metrics/)：$0.0025/次
- [TikTok 视频评论关键词](https://okdata.online/zh/apis/tiktok/videos/comment_keywords/list/)：$0.0025/次 · 每页约 20 条榜单
- [TikTok 账号粉丝国家分布](https://okdata.online/zh/apis/tiktok/users/audience/get/)：$0.12/次
