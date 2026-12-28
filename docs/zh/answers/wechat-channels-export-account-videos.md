网页版：https://okdata.online/zh/answers/wechat-channels-export-account-videos/

# 怎么导出一个视频号博主的全部作品？

> 把一个视频号账号发过的视频一页页拉下来，带点赞、评论、转发和收藏，存成表格。账号 ID 怎么拿、置顶视频怎么处理、每个账号要花多少钱。

**简短回答：**先用 okdata 的视频号账号搜索按名称换到 v2_…@finder 账号 ID（$0.022），再用视频号账号作品从新到旧一页页拉，每页约 15 条，$0.045 一次，每条带点赞、评论、转发和收藏。作品总数在账号信息里；有 300 条作品的账号要翻 20 页，共 $0.90。

想复盘一个竞品视频号：哪些视频数据好、多久发一条、反复在讲什么。要的是一张表，主页上每条视频一行，带发布时间和互动数据。视频号没有网页版主页，手机上也只能一条条往下翻。视频号账号作品接口按账号 ID 从新到旧分页返回作品，翻到底就是全部。

## 调用步骤

1. **拿账号 ID。** 用[视频号账号搜索](/zh/apis/wechat_channels/users/search/)按名称搜，返回 `v2_` 开头、`@finder` 结尾的账号 ID。App 里能看到的 `sph` 开头的视频号 ID 接口不认。手上有这个号的任意一条视频，也可以从[作品详情](/zh/apis/wechat_channels/videos/get/)的 `author.id` 读到。
2. **看作品数。** [视频号账号信息](/zh/apis/wechat_channels/users/get/)返回名称、简介和 `posts`（作品数），用它估算要翻几页。
3. **逐页拉作品。** 把账号 ID 传给[视频号账号作品](/zh/apis/wechat_channels/users/videos/list/)，每页约 15 条，每条有数字作品 ID、描述、发布时间，以及点赞、评论、转发和收藏数。把 `page.next_cursor` 作为 `cursor` 传回去，直到 `page.has_more` 为 false。账号 ID 里的 `@` 要做 URL 编码。

## 实测示例

2026 年 11 月 20 日查了“瑞幸咖啡”官方账号。账号信息返回 `posts` 为 3085，粉丝数和获赞数是 null。作品第一页 15 条，排在最前面的两条是置顶视频，分别发于 2026 年 6 月和 2025 年 3 月，从第三条开始才是按时间倒序的最新作品。第二条置顶视频是这样的：

```json
{
  "id": "14604223065042978940",
  "title": "和刘亦菲一起鲜萃轻轻茉莉",
  "published_at": "2025-03-02T23:44:16.000Z",
  "metrics": { "likes": 65902, "comments": 2095, "shares": 26348, "favorites": 97802 }
}
```

同一页里最新的一条发于前一天，点赞 49、评论 4。

## 每个账号的费用

| 作品数 | 调用次数 | 费用 |
|---|---|---|
| 60 | 4 | $0.18 |
| 300 | 20 | $0.90 |
| 3085（上面的瑞幸咖啡） | 206 | $9.27 |

找 ID 和看作品数各再加一次，共 $0.044，同一个账号只需要做一次。之后每周更新只拉第一页，碰到已经存过的作品 ID 就停。

## 脚本

```python
import os, requests

URL = "https://api.okdata.online/v1/wechat_channels/list/user_videos"
HEAD = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
params, rows = {"id": "v2_…@finder"}, []   # 换成要导出的账号 ID

while True:
    body = requests.get(URL, headers=HEAD, params=params, timeout=60).json()
    for v in body["data"]["items"]:
        m = v["metrics"]
        rows.append((v["id"], v["published_at"], m["likes"], m["comments"], m["shares"], m["favorites"], v["text"]))
    if not body["page"]["has_more"]:
        break
    params["cursor"] = body["page"]["next_cursor"]
print(len(rows), "videos")
```

## 注意事项

- **置顶视频排在最前面。** 头几条可能是很久以前的视频。做增量更新时，不要一碰到旧视频就停，先跳过置顶的那几条。
- **没有播放量。** 视频号不公开播放次数，`metrics.views` 是 null。粉丝数和账号获赞总数很多账号也不公开。
- **游标 24 小时内有效。** 大账号分几天导的话，从头再翻，用作品 ID 去重。
- **账号 ID 认准一个。** 重名账号很多，搜索后先核对名称和认证主体，再把 ID 存下来复用。

## 相关

- 这些视频下的评论：[视频号视频的评论怎么批量导出？](/zh/answers/wechat-channels-export-comments/)
- 按关键词找视频：[视频号视频怎么按关键词搜索，拿到播放、点赞和评论数？](/zh/answers/wechat-channels-video-search-likes-comments/)
- 带花费明细的分步教程：[拉取一个视频号账号的全部视频](/zh/guides/wechat-channels-user-videos/)
- 定期盯多个竞品账号：[竞品监测](/zh/solutions/competitor-monitoring/)

## 用到的接口

- [视频号账号搜索](https://okdata.online/zh/apis/wechat_channels/users/search/) `wechat_channels.users.search`：$0.022/次 · 每页约 1 个账号
- [视频号账号信息](https://okdata.online/zh/apis/wechat_channels/users/get/) `wechat_channels.users.get`：$0.022/次
- [视频号账号作品](https://okdata.online/zh/apis/wechat_channels/users/videos/list/) `wechat_channels.users.videos.list`：$0.045/次 · 每页约 15 条视频

## 更多微信视频号内容

- [微信视频号 API](https://okdata.online/zh/apis/wechat_channels/)
- [怎么批量导出视频号视频的评论和回复](https://okdata.online/zh/guides/wechat-channels-video-comments/)
- [视频号 API Python 教程：搜索、作品、账号和评论（2026）](https://okdata.online/zh/guides/wechat-channels-api-python/)
- [怎么拉取一个视频号账号发布的全部视频](https://okdata.online/zh/guides/wechat-channels-user-videos/)
- [视频号账号 ID（v2_…@finder）是什么，为什么 sph 开头的视频号 ID 用不了？](https://okdata.online/zh/answers/wechat-channels-finder-id/)
- [抖音、小红书、视频号的数据有没有一个 API 能统一拿到？](https://okdata.online/zh/answers/douyin-xiaohongshu-wechat-channels-one-api/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [视频号点赞过了 10 万就分不出高低，怎么比哪条视频更火？](https://okdata.online/zh/answers/wechat-channels-likes-100k-cap/)
- [视频号视频的评论怎么批量导出？](https://okdata.online/zh/answers/wechat-channels-export-comments/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)
- [账号搜索接口](https://okdata.online/zh/roles/accounts-search/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-20）：

- https://developers.weixin.qq.com/community/develop/doc/000e42d1758608724f125fd296b800
- https://developers.weixin.qq.com/community/develop/doc/000080cf5c46f8fa029298f7066800
- https://www.52pojie.cn/thread-2054911-1-1.html

更新于 2026-11-20
