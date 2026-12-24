# 视频号视频文件地址 API

> 按分享链接取视频号视频的下载地址：视频文件（MP4）、封面和标题。链接带签名，几小时内会失效，取到后请尽快下载。

网页版：https://okdata.online/zh/apis/wechat_channels/videos/media/get/

- **接口**：`GET /v1/wechat_channels/get/video_media`
- **ID**：`wechat_channels.get.video_media`
- **价格**：$0.022/次
- **返回**：一个 PostMedia 对象（`data.item`）
- **状态**：预览
- **适合**：内容调研

## 价格

每次调用 $0.022，返回一个结果。查 1,000 次共 $22.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `url` | string | 是 |  | 视频的分享链接，形如 https://weixin.qq.com/sph/…：在微信里打开视频，点右上角 ··· 选「复制链接」。（例：`https://weixin.qq.com/sph/As0liHeOg6`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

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
curl -G "https://api.okdata.online/v1/wechat_channels/get/video_media" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://weixin.qq.com/sph/As0liHeOg6'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/wechat_channels/get/video_media",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://weixin.qq.com/sph/As0liHeOg6"},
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
const url = new URL('https://api.okdata.online/v1/wechat_channels/get/video_media');
url.searchParams.set('url', "https://weixin.qq.com/sph/As0liHeOg6");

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
    "capability": "wechat_channels.get.video_media",
    "url": "https://weixin.qq.com/sph/As0liHeOg6"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「视频号视频文件地址」查一下，总结返回的结果。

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
    "capability": "wechat_channels.get.video_media",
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

所有错误同一种结构：code、request_id、message 和 message_zh（每个 code 一句固定的话）、charged、retry、retry_after_seconds、param 和 docs_url，具体问题写在 problems 里。请求到了平台的调用出错（查不到、平台失败或超时）时，按这个接口的价格计一次费，charged 为 true，并给出 amount；参数错误这类还没请求到平台的错误不扣费；这个接口的 not_found 至少收 $0.022。只有 settlement_unknown 的扣费结果要查询后才知道。完整列表：https://okdata.online/zh/docs/errors/

## 常见问题

### 视频号视频文件地址接口多少钱？

每次调用 $0.022，返回一个结果。查 1,000 次共 $22.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 可以直接传分享链接吗？

可以。把链接放进 url 参数，okdata 会从中解析出 ID，短链接也行。

### 需要微信视频号账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是微信视频号上的公开数据，不会用到你自己的微信视频号账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 微信视频号不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 微信视频号的其他接口

- [视频号视频搜索](https://okdata.online/zh/apis/wechat_channels/videos/search/)：$0.095/次 · 每页约 10 条视频
- [视频号账号搜索](https://okdata.online/zh/apis/wechat_channels/users/search/)：$0.022/次 · 每页约 1 个账号
- [视频号账号信息](https://okdata.online/zh/apis/wechat_channels/users/get/)：$0.022/次
- [视频号账号作品](https://okdata.online/zh/apis/wechat_channels/users/videos/list/)：$0.045/次 · 每页约 15 条视频
- [视频号作品详情](https://okdata.online/zh/apis/wechat_channels/videos/get/)：$0.022/次
- [视频号作品评论](https://okdata.online/zh/apis/wechat_channels/videos/comments/list/)：$0.022/次 · 每页约 25 条评论
- [视频号评论回复](https://okdata.online/zh/apis/wechat_channels/comments/replies/list/)：$0.022/次 · 每页约 20 条评论
- [视频号直播回放](https://okdata.online/zh/apis/wechat_channels/users/live_replays/list/)：$0.022/次 · 每页约 48 条帖子
- [视频号作品分享链接](https://okdata.online/zh/apis/wechat_channels/videos/share_link/get/)：$0.022/次
- [视频号账号合集](https://okdata.online/zh/apis/wechat_channels/users/collections/list/)：$0.022/次 · 每页约 7 条结果
- [视频号合集视频](https://okdata.online/zh/apis/wechat_channels/collections/videos/list/)：$0.022/次 · 每页约 20 条视频
- [视频号作品互动数据](https://okdata.online/zh/apis/wechat_channels/videos/metrics/)：$0.022/次
- [互选视频号达人详情](https://okdata.online/zh/apis/wechat_channels/huxuan/creators/get/)：$0.095/次
- [互选视频号达人作品](https://okdata.online/zh/apis/wechat_channels/huxuan/creators/videos/list/)：$0.19/次 · 每页约 20 条视频
- [互选视频号视频数据](https://okdata.online/zh/apis/wechat_channels/huxuan/videos/get/)：$0.095/次
- [互选视频号热门内容](https://okdata.online/zh/apis/wechat_channels/huxuan/videos/trending/)：$0.095/次 · 每页约 48 条视频
- [视频号开播状态](https://okdata.online/zh/apis/wechat_channels/live/users/get/)：$0.022/次
- [视频号直播间详情](https://okdata.online/zh/apis/wechat_channels/live/rooms/get/)：$0.022/次
- [视频号号内搜索](https://okdata.online/zh/apis/wechat_channels/users/videos/search/)：$0.022/次 · 每页约 20 条视频
- [视频号视频转文字](https://okdata.online/zh/apis/wechat_channels/videos/transcript/get/)：$0.19/次
