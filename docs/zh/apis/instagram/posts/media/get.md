# Instagram 帖子/Reel 文件地址 API

> 按短码或链接取 Instagram 帖子或 Reel 的下载地址：视频文件（有多个版本时都给），轮播帖每张图的原图，以及封面和时长。链接会过期，多数几小时内失效，请拿到后尽快下载。

网页版：https://okdata.online/zh/apis/instagram/posts/media/get/

- **接口**：`GET /v1/instagram/get/post_media`
- **ID**：`instagram.get.post_media`
- **价格**：$0.005/次
- **返回**：一个 PostMedia 对象（`data.item`）
- **状态**：预览
- **适合**：内容调研

## 价格

每次调用 $0.005，返回一个结果。查 1,000 次共 $5.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 否 |  | 帖子短码：链接里 /p/ 或 /reel/ 后面那一段。id 和 url 二选一。（例：`DeCPVhERA8e`） |
| `url` | string | 否 |  | 分享链接或网页地址，会从中解析出 ID。（例：`https://www.instagram.com/p/DeCPVhERA8e/`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

id 和 url 给一个就行。 
cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [PostMedia](https://okdata.online/zh/docs/objects/post_media/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `post_id` | string | 查询的作品 ID。 |
| `url` | string \| null | 作品页面地址。 |
| `type` | string | video：视频作品；image：图文作品（图片，以及实况图里的短视频）。 |
| `title` | string \| null | 作品标题或文案，平台原文。 |
| `duration_seconds` | number \| null | 视频时长（秒）；图文为 null。 |
| `cover_url` | string \| null | 封面图（同样会过期）。 |
| `files` | MediaFile[] | 文件列表：视频按清晰度从高到低，然后是单独音轨，再是按顺序排列的图片。 |
| `referer` | string \| null | 下载时把它作为 Referer 请求头发送（不带会被拒绝）；不需要时为 null。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/instagram/get/post_media" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=DeCPVhERA8e'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/instagram/get/post_media",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "DeCPVhERA8e"},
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
const url = new URL('https://api.okdata.online/v1/instagram/get/post_media');
url.searchParams.set('id', "DeCPVhERA8e");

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
    "capability": "instagram.get.post_media",
    "id": "DeCPVhERA8e"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Instagram 帖子/Reel 文件地址」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "post_id": "7616698712974233253",
      "url": "https://www.douyin.com/video/7616698712974233253",
      "type": "video",
      "title": "三天两晚怎么收拾行李",
      "duration_seconds": 42.7,
      "cover_url": "https://p3-sign.douyinpic.com/cover.webp",
      "files": [
        {
          "kind": "video",
          "url": "https://v3-dy-o.zjcdn.com/video/tos/cn/video.mp4",
          "backup_urls": null,
          "width": 720,
          "height": 1280,
          "bitrate": 475143,
          "quality": "720p",
          "size_bytes": 2536195
        }
      ],
      "referer": "https://www.bilibili.com/"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "instagram.get.post_media",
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

### Instagram 帖子/Reel 文件地址接口多少钱？

每次调用 $0.005，返回一个结果。查 1,000 次共 $5.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 可以直接传分享链接吗？

可以。把链接放进 url 参数，okdata 会从中解析出 ID，短链接也行。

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
- [Instagram 音乐搜索](https://okdata.online/zh/apis/instagram/music/search/)：$0.005/次 · 每页约 10 条结果
- [Instagram 探索页内容](https://okdata.online/zh/apis/instagram/explore/posts/list/)：$0.0025/次 · 每页约 12 条帖子
- [Instagram 账号互动数据](https://okdata.online/zh/apis/instagram/users/metrics/)：$0.0025/次
- [Instagram 帖子搜索](https://okdata.online/zh/apis/instagram/posts/search/)：$0.022/次 · 每页约 20 条帖子
