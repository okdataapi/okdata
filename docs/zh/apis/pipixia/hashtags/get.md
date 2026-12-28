# 皮皮虾话题详情 API

> 按话题 ID 取皮皮虾话题：名称、简介、作品数和浏览数，ext 里有关注数、访问数和图标。话题下的作品用 pipixia.list.hashtag_posts。

网页版：https://okdata.online/zh/apis/pipixia/hashtags/get/

- **接口**：`GET /v1/pipixia/get/hashtag`
- **ID**：`pipixia.get.hashtag`
- **价格**：$0.0025/次
- **返回**：一个 Topic 对象（`data.item`）
- **状态**：预览
- **适合**：热点研究

## 价格

每次调用 $0.0025，返回一个结果。查 1,000 次共 $2.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 话题 ID。（例：`129559`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Topic](https://okdata.online/zh/docs/objects/topic/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | ID，可原样传给需要它的接口。 |
| `name` | string | 话题名称。 |
| `url` | string \| null | 话题页链接。 |
| `description` | string \| null | 话题简介；没有时为 null。 |
| `metrics` | TopicMetrics | 抓取时的数据。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/pipixia/get/hashtag" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=129559'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/pipixia/get/hashtag",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "129559"},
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
const url = new URL('https://api.okdata.online/v1/pipixia/get/hashtag');
url.searchParams.set('id', "129559");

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
    "capability": "pipixia.get.hashtag",
    "id": "129559"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「皮皮虾话题详情」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": null,
      "name": null,
      "url": null,
      "description": null,
      "metrics": {
        "views": null,
        "posts": null
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "pipixia.get.hashtag",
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

### 皮皮虾话题详情接口多少钱？

每次调用 $0.0025，返回一个结果。查 1,000 次共 $2.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要皮皮虾账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是皮皮虾上的公开数据，不会用到你自己的皮皮虾账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 皮皮虾不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 皮皮虾的其他接口

- [皮皮虾作品搜索](https://okdata.online/zh/apis/pipixia/posts/search/)：$0.0025/次 · 每页约 18 条帖子
- [皮皮虾作品详情](https://okdata.online/zh/apis/pipixia/posts/get/)：$0.0025/次
- [皮皮虾作品评论](https://okdata.online/zh/apis/pipixia/posts/comments/list/)：$0.0025/次 · 每页约 20 条评论
- [皮皮虾热榜](https://okdata.online/zh/apis/pipixia/posts/trending/)：$0.0025/次 · 每页约 20 条帖子
- [皮皮虾首页推荐](https://okdata.online/zh/apis/pipixia/home/posts/list/)：$0.0025/次 · 每页约 12 条帖子
- [皮皮虾热搜词](https://okdata.online/zh/apis/pipixia/trends/list/)：$0.0025/次 · 每页约 10 条榜单
- [皮皮虾话题下的作品](https://okdata.online/zh/apis/pipixia/hashtags/posts/list/)：$0.0025/次 · 每页约 12 条帖子
- [皮皮虾用户资料](https://okdata.online/zh/apis/pipixia/users/get/)：$0.0025/次
- [皮皮虾用户作品](https://okdata.online/zh/apis/pipixia/users/posts/list/)：$0.0025/次 · 每页约 20 条帖子
