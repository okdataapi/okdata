网页版：https://okdata.online/zh/answers/tiktokapi-emptyresponseexception/

# TikTokApi 一直报 EmptyResponseException，有没有更稳的 TikTok 数据获取方式？

> TikTokApi 为什么会报 EmptyResponseException，先试哪些办法，以及怎么把视频、账号、搜索和评论的调用换成托管的 TikTok 接口。

**简短回答：**EmptyResponseException 说明 TikTok 把你的自动化浏览器当成了机器人，直接返回空内容。如果只需要公开数据，用托管接口可以省掉浏览器、ms_token 和代理：okdata 查一条视频 $0.0025，查一个账号 $0.0025，搜索一页约 30 条视频 $0.0025，参数错误这类还没请求平台就被拦下的调用不收费。

上周五脚本在自己电脑上跑得好好的，周一部署到服务器，每次调用 `video.info()`、`user.info()` 都报 `EmptyResponseException: TikTok returned an empty response`。代码本身没问题。TikTokApi 是通过 Playwright 开一个无头浏览器去访问 TikTok，TikTok 的风控认定这个浏览器背后不是真人，于是回了一个空响应。

## 换方案之前可以先试试

库自带的报错信息里就列了几条，小规模用确实有效：

1. 从已登录浏览器的 Cookie 里复制一个新的 `ms_token` 传进去。
2. 用 `headless=False` 运行，或者换成 `browser="webkit"`。
3. 把机房 IP 换成住宅代理，请求放慢。

麻烦在于维护。token 会过期，代理要花钱，TikTok 前端一改版又可能全部失效。如果你的目的只是读取公开数据，用不着操作账号，那浏览器这一层可以整个拿掉。

## 不开浏览器的同等调用

| TikTokApi 里的写法 | 对应接口 | 价格 |
|---|---|---|
| `api.video(url=...).info()` | [TikTok 视频详情](/zh/apis/tiktok/videos/get/) | $0.0025 |
| `api.user(username).info()` | [TikTok 账号信息](/zh/apis/tiktok/users/get/) | $0.0025 |
| 按关键词搜视频（社区里呼声很高的需求） | [TikTok 视频搜索](/zh/apis/tiktok/videos/search/) | 每页 $0.0025 |
| `video.comments()` | [TikTok 视频评论](/zh/apis/tiktok/videos/comments/list/) | 每页 $0.0025 |
| `api.user(username).videos()` | [TikTok 账号作品](/zh/apis/tiktok/users/videos/list/) | 每页 $0.0025 |
| `api.hashtag(name=...).videos()` | [TikTok 话题视频](/zh/apis/tiktok/hashtags/videos/list/) | 每页 $0.0035 |
| `api.trending.videos()` | [TikTok 推荐流](/zh/apis/tiktok/videos/trending/) | 每页 $0.005 |
| `video.bytes()` | [TikTok 视频文件地址](/zh/apis/tiktok/videos/media/get/) | $0.0025 |

有两点不一样：推荐流是 TikTok 在某个国家给新用户看的内容，不是哪个登录账号的个性化推荐；视频文件返回的是下载链接，不是文件本身。

```python
import os, requests

API = "https://api.okdata.online/v1"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def call(path, **params):
    body = requests.get(f"{API}/{path}", headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        # 每个错误都会说明是否扣费、要不要重试
        raise RuntimeError(f"{body['code']} charged={body['charged']} retry={body['retry']}")
    return body["data"]

video = call("tiktok/videos/get", url="https://www.tiktok.com/@scout2015/video/6718335390845095173")["item"]
author = call("tiktok/users/get", username=video["author"]["username"])["item"]
print(video["metrics"]["views"], video["metrics"]["likes"], author["followers"])
```

## 代码里要改的地方

- 返回的是普通 JSON，所有平台同一种结构：单个对象在 `data.item`，列表在 `data.items`，翻页看 `page.next_cursor`。不用写异步，也不用管浏览器的启动和关闭。
- 出错时返回错误码。`busy`、`fetch_failed` 值得重试，`not_found` 说明视频或账号已经没了。这几种只要请求到了平台，都照常计一次费，完整列表见[错误说明](/zh/docs/errors/)。
- 字段名和 TikTok 原始 JSON 不一样：`playCount` 对应 `metrics.views`，`diggCount` 对应 `metrics.likes`。

## 什么时候继续用 TikTokApi

如果一个月只跑几百次请求，而且在家里的网络下还能正常用，那就留着它，开源免费。有学术身份、要做大规模研究的，官方的 Research API 才是正路。

## 用到的接口

- [TikTok 视频详情](https://okdata.online/zh/apis/tiktok/videos/get/) `tiktok.videos.get`：$0.0025/次
- [TikTok 账号信息](https://okdata.online/zh/apis/tiktok/users/get/) `tiktok.users.get`：$0.0025/次
- [TikTok 视频搜索](https://okdata.online/zh/apis/tiktok/videos/search/) `tiktok.videos.search`：$0.0025/次 · 每页约 30 条视频
- [TikTok 视频评论](https://okdata.online/zh/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`：$0.0025/次 · 每页约 50 条评论
- [TikTok 账号作品](https://okdata.online/zh/apis/tiktok/users/videos/list/) `tiktok.users.videos.list`：$0.0025/次 · 每页约 10 条视频
- [TikTok 话题作品](https://okdata.online/zh/apis/tiktok/hashtags/videos/list/) `tiktok.hashtags.videos.list`：$0.0035/次 · 每页约 20 条视频
- [TikTok 热门推荐](https://okdata.online/zh/apis/tiktok/videos/trending/) `tiktok.videos.trending`：$0.005/次 · 每页约 15 条视频
- [TikTok 视频文件地址](https://okdata.online/zh/apis/tiktok/videos/media/get/) `tiktok.videos.media.get`：$0.0025/次

## 更多TikTok内容

- [TikTok API](https://okdata.online/zh/apis/tiktok/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么拉取 TikTok 创意中心热门广告，再到广告库里查某个品牌](https://okdata.online/zh/guides/tiktok-creative-center-top-ads/)
- [怎么按关键词批量采集 TikTok Shop 商品评价](https://okdata.online/zh/guides/tiktok-shop-product-reviews/)
- [通过 API 拿 1000 条 TikTok 视频或评论要多少钱？](https://okdata.online/zh/answers/tiktok-api-cost-per-1000/)
- [TikTok Research API 谁能申请？每天能调多少次？企业能用吗？](https://okdata.online/zh/answers/tiktok-research-api-access/)
- [TikTok Research API 只给高校研究者，企业要拿 TikTok 公开数据用什么？](https://okdata.online/zh/answers/tiktok-research-api-alternative/)
- [有没有按次付费、能拿 TikTok 和 X（推特）公开数据的 API？](https://okdata.online/zh/answers/tiktok-x-pay-per-call-api/)
- [TikTok Display API 能读取别人账号的视频和评论吗？](https://okdata.online/zh/answers/tiktok-display-api-other-accounts/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [话题内容接口](https://okdata.online/zh/roles/topics-posts-list/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/davidteather/TikTok-Api/issues/1242
- https://github.com/davidteather/TikTok-Api/issues/1116
- https://github.com/davidteather/TikTok-Api/issues/1049

更新于 2026-12-12
