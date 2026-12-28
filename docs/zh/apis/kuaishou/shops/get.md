# 快手小店店铺资料 API

> 按卖家用户 ID 或链接取一个快手小店：店名、链接、头像、粉丝数、店铺体验分（ratings.店铺体验分，满分 5）和买家给的标签；ext 里有体验分等级（如 优秀）、店铺星级、总销量、快手写法的回头客人数（如 273.3万）、每个标签的买家人数，以及店内热搜词。销量和粉丝数快手会取整，ext.sold_estimated、ext.followers_estimated 为 true 时即取整过。没有小店的账号按找不到处理。卖家 ID 即商品的 shop.id（kuaishou.get.product），也是 kuaishou.get.user 用的用户 ID。

网页版：https://okdata.online/zh/apis/kuaishou/shops/get/

- **接口**：`GET /v1/kuaishou/get/shop`
- **ID**：`kuaishou.get.shop`
- **价格**：$0.012/次
- **返回**：一个 Shop 对象（`data.item`）
- **状态**：预览
- **适合**：竞品监控、选品定价

## 价格

每次调用 $0.012，返回一个结果。查 1,000 次共 $12.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 卖家用户 ID（一串数字，即商品的 shop.id），或店铺的 app.kwaixiaodian.com 链接。（例：`1724232032`） |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Shop](https://okdata.online/zh/docs/objects/shop/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 店铺或供应商 ID：淘宝是卖家 ID，1688 是会员 ID（b2b-…）。 |
| `url` | string \| null | 店铺页面。 |
| `name` | string | 店铺名或公司名。 |
| `logo_url` | string \| null | 店铺 logo。 |
| `location` | string \| null | 所在地，以商城显示为准。 |
| `followers` | integer \| null | 关注或收藏店铺的人数。 |
| `ratings` | object \| null | 商城给店铺的各项评分，按显示的名称，数值（5.0、4.7）。 |
| `tags` | string[] \| null | 商城给店铺的标签：工厂、旗舰店、入驻年限、服务等。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/kuaishou/get/shop" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1724232032'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/kuaishou/get/shop",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1724232032"},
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
const url = new URL('https://api.okdata.online/v1/kuaishou/get/shop');
url.searchParams.set('id', "1724232032");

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
    "capability": "kuaishou.get.shop",
    "id": "1724232032"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「快手小店店铺资料」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "b2b-2222843280068b7e78",
      "url": "https://shop425752538.taobao.com",
      "name": "徐州朗安玻璃制品有限公司",
      "logo_url": null,
      "location": "江苏 铜山县",
      "followers": 67063,
      "ratings": {
        "综合体验": 4.7
      },
      "tags": [
        "源头工厂"
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "kuaishou.get.shop",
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

### 快手小店店铺资料接口多少钱？

每次调用 $0.012，返回一个结果。查 1,000 次共 $12.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要快手账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是快手上的公开数据，不会用到你自己的快手账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 快手不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 快手的其他接口

- [快手视频搜索](https://okdata.online/zh/apis/kuaishou/videos/search/)：$0.022/次 · 每页约 10 条视频
- [快手作品详情](https://okdata.online/zh/apis/kuaishou/videos/get/)：$0.0025/次
- [快手作品评论](https://okdata.online/zh/apis/kuaishou/videos/comments/list/)：$0.0025/次 · 每页约 20 条评论
- [快手评论回复](https://okdata.online/zh/apis/kuaishou/comments/replies/list/)：$0.0025/次 · 每页约 20 条评论
- [快手账号信息](https://okdata.online/zh/apis/kuaishou/users/get/)：$0.022/次
- [快手账号搜索](https://okdata.online/zh/apis/kuaishou/users/search/)：$0.022/次 · 每页约 20 个账号
- [快手账号作品](https://okdata.online/zh/apis/kuaishou/users/videos/list/)：$0.022/次 · 每页约 20 条视频
- [快手热榜](https://okdata.online/zh/apis/kuaishou/trends/list/)：$0.0025/次 · 每页约 51 条榜单
- [快手账号开播状态](https://okdata.online/zh/apis/kuaishou/live/users/get/)：$0.0025/次
- [快手直播榜](https://okdata.online/zh/apis/kuaishou/live/rooms/trending/)：$0.0025/次 · 每页约 50 条结果
- [快手购物榜热销商品](https://okdata.online/zh/apis/kuaishou/live/products/trending/)：$0.0025/次 · 每页约 50 个商品
- [快手视频转文字](https://okdata.online/zh/apis/kuaishou/videos/transcript/get/)：$0.06/次
- [快手视频文件地址](https://okdata.online/zh/apis/kuaishou/videos/media/get/)：$0.0025/次
- [快手分类热榜](https://okdata.online/zh/apis/kuaishou/hotspots/list/)：$0.0025/次 · 每页约 50 条榜单
- [快手品牌榜](https://okdata.online/zh/apis/kuaishou/brands/trending/)：$0.0025/次 · 每页约 50 条榜单
- [快手音乐榜](https://okdata.online/zh/apis/kuaishou/music/trending/)：$0.0025/次 · 每页约 25 条结果
- [快手直播搜索](https://okdata.online/zh/apis/kuaishou/live/search/)：$0.022/次 · 每页约 10 条结果
- [快手热搜人物榜](https://okdata.online/zh/apis/kuaishou/users/trending/)：$0.0025/次 · 每页约 50 个账号
- [快手精选推荐](https://okdata.online/zh/apis/kuaishou/home/videos/list/)：$0.0025/次 · 每页约 4 条视频
- [快手音乐搜索](https://okdata.online/zh/apis/kuaishou/music/search/)：$0.022/次 · 每页约 48 条结果
- [快手图文作品搜索](https://okdata.online/zh/apis/kuaishou/images/search/)：$0.022/次 · 每页约 20 条帖子
- [快手小店商品详情](https://okdata.online/zh/apis/kuaishou/products/get/)：$0.035/次
- [快手小店商品带图评价](https://okdata.online/zh/apis/kuaishou/products/reviews/list/)：$0.035/次 · 每页约 10 条评价
