网页版：https://okdata.online/zh/answers/douyin-creator-all-videos/

# 怎么获取一个抖音账号发布的全部视频？

> 从主页链接出发，按从新到旧列出抖音账号的全部公开视频，带点赞、评论、分享和收藏。步骤、代码和每个账号的费用。

**简短回答：**先用主页链接查一次账号，拿到它的 sec_uid 和作品数，再翻 okdata 的抖音账号作品列表接口，每页约 20 条，$0.0025 一次。有 400 条作品的账号要翻 20 页，加上查账号那一次，共 $0.0525。

你想把竞品的整个抖音作品库放进一张表：每条视频什么时候发的、文案说了什么、数据怎么样，看看他们在什么方向上反复加码。读主页的工具常常只拿到第一屏，翻一页就停，或者漏掉最新发的几条。两个接口就能搞定：先查一次账号，再把作品列表翻完。

## 两个接口

1. **[抖音账号信息](/zh/apis/douyin/users/get/)**，`url=` 填主页链接（`douyin.com/user/...` 或 v.douyin.com 分享短链）。返回 `id`，也就是账号的 sec_uid，另外有粉丝数、获赞总数和作品数 `posts`。
2. **[抖音账号作品列表](/zh/apis/douyin/users/videos/list/)**，传入这个 `id`。每页约 20 条，从新到旧，带视频 ID、链接、文案、发布时间、点赞、评论、分享、收藏和话题标签。把 `page.next_cursor` 传回去，直到 `page.has_more` 为 false。

## 每个账号的费用

| 主页作品数 | 调用次数 | 费用 |
|---|---|---|
| 100 | 1 + 5 | $0.015 |
| 400 | 1 + 20 | $0.0525 |
| 20 个竞品，每周取第一页，一年 | 1,040 | $2.60 |

## 脚本

```python
import os, requests

API, HEAD = "https://api.okdata.online", {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
prof = requests.get(API + "/v1/douyin/get/user", headers=HEAD,
                    params={"url": "https://www.douyin.com/user/MS4wLjABAAAA..."}, timeout=60).json()["data"]["item"]

videos, params = [], {"id": prof["id"]}
while True:
    body = requests.get(API + "/v1/douyin/list/user_videos", headers=HEAD, params=params, timeout=60).json()
    videos += body["data"]["items"]
    if not body["page"]["has_more"]:
        break
    params["cursor"] = body["page"]["next_cursor"]
print(prof["name"], len(videos), "of", prof["posts"])
```

## 注意事项

- 作品列表要的是 sec_uid（`MS4wLjABAAAA...`），不是 App 里显示的抖音号。账号信息接口会把链接转成它。
- 置顶视频可能排在最前面，不按时间；在意顺序的话，按 `published_at` 再排一遍。
- 私密、仅好友可见和已删除的视频不公开，所以列表条数可能少于 `posts`。
- 别人视频的播放量不公开，`metrics.views` 通常为 null。

## 其他选择

TikTokDownloader、Douyin_TikTok_Download_API 可以用你自己的 Cookie 把账号下的视频文件下载下来，适合做归档。抖音开放平台只能拿到授权了你应用的账号的视频，适合自己的账号或客户的账号。要定期盯多个竞品，可以看[竞品监测方案](/zh/solutions/competitor-monitoring/)。

## 用到的接口

- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频
- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) `douyin.users.get`：$0.0025/次
- [抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/) `douyin.videos.get`：$0.0025/次

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [怎么从主页链接拿到抖音用户的 sec_uid？](https://okdata.online/zh/answers/douyin-sec-uid/)
- [抖音工具老提示 Cookie 失效，怎样才能不再依赖 Cookie？](https://okdata.online/zh/answers/douyin-cookie-expired/)
- [扣子（Coze）或 Dify 工作流里，怎么不用 Cookie 拿到抖音、小红书数据？](https://okdata.online/zh/answers/coze-dify-douyin-xiaohongshu-data/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/jiji262/douyin-downloader/issues/155
- https://github.com/yt-dlp/yt-dlp/issues/2120

更新于 2026-11-12
