网页版：https://okdata.online/zh/answers/tiktok-research-api-alternative/

# TikTok Research API 只给高校研究者，企业要拿 TikTok 公开数据用什么？

> TikTok Research API 只对通过审核的非营利学术机构开放。企业怎么拿到 TikTok 公开的视频、评论和账号数据，用哪几个接口，大概花多少钱。

**简短回答：**申请不到 TikTok Research API 的企业，可以只用一个 API key 通过 okdata 读取同类公开数据：视频搜索每页约 30 条，$0.0025；视频详情 $0.0025 一条；账号信息 $0.0025 一个；评论每页 $0.0025。不用填申请表，不需要高校身份，也不用排队等审核。

很常见的经历：品牌方的洞察团队兴冲冲去填 TikTok Research API 的申请表，填到一半才把资格要求看仔细。这个接口只开放给美国、欧洲经济区、英国、加拿大和瑞士的学术机构研究者，欧盟的非营利研究机构，以及研究青少年网络安全的巴西学术或非营利机构，每个项目都要审核。公司不符合条件，替公司干活的代理商也不符合。可团队真正想要的东西并不复杂：大家在这个品类下发了哪些视频，视频底下评论在说什么，相关博主体量多大。这些都是公开信息，绕开 Research API 也能拿到。

## 企业常用的四个接口

| 想要的数据 | 接口 | 价格 |
|---|---|---|
| 某个关键词下的视频 | [TikTok 视频搜索](/zh/apis/tiktok/videos/search/) | 每页约 30 条，$0.0025 |
| 单条视频的数据（ID 或链接） | [TikTok 视频详情](/zh/apis/tiktok/videos/get/) | $0.0025 |
| 视频下的评论 | [TikTok 视频评论](/zh/apis/tiktok/videos/comments/list/) | 每页约 50 条，$0.0025 |
| 账号的粉丝、获赞和作品数 | [TikTok 账号信息](/zh/apis/tiktok/users/get/) | $0.0025 |

举个月度品类扫描的例子：20 个关键词各翻 5 页，播放最高的 30 条视频各拉 4 页评论，再查 100 个博主的账号信息，合计 $0.80。按次计费，没有套餐和最低消费，新注册的账户一般自带 $0.20 试用额度。

## 先跑一遍

```python
import os, requests

API = "https://api.okdata.online/v1"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(f"{API}/{path}", headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

videos = get("tiktok/videos/search", query="protein bar", sort="most_liked")["items"]
creators = {v["author"]["username"] for v in videos if v["author"]["username"]}
for handle in sorted(creators)[:10]:
    p = get("tiktok/users/get", username=handle)["item"]
    print(handle, p["followers"], p["likes"], p["posts"])
```

## 和 Research API 比，少了什么

选之前先把差距想清楚：

- Research API 允许按日期区间和地区查询。这里的搜索两样都没有，只能拿到结果后按 `published_at` 自己筛。
- 粉丝列表、评论的回复楼层、某个账号的完整作品列表，这套接口里都没有。
- 拿到的是 TikTok 当下公开展示的数据。私密账号和已删除的视频返回 `not_found`。

## 什么情况下走别的路

如果你本身就是符合条件的高校研究者，先申请 [Research API](https://developers.tiktok.com/doc/about-research-api/)，免费，而且就是为研究设计的。要看自己账号或广告的数据，用 TikTok 自家的商业工具，或者让用户授权你的应用后走 Display API。至于上面这种企业场景，[竞品监测方案](/zh/solutions/competitor-monitoring/)里有一套完整的每周流程可以照着做。

Research API 谁能申请、每天能调多少，按 TikTok 官方页面整理在 [TikTok Research API 申请条件和额度](/zh/answers/tiktok-research-api-access/)；各条路线拿 1,000 条视频或评论分别多少钱，见 [TikTok 每 1,000 条多少钱](/zh/answers/tiktok-api-cost-per-1000/)。

## 用到的接口

- [TikTok 视频搜索](https://okdata.online/zh/apis/tiktok/videos/search/) `tiktok.videos.search`：$0.0025/次 · 每页约 30 条视频
- [TikTok 视频详情](https://okdata.online/zh/apis/tiktok/videos/get/) `tiktok.videos.get`：$0.0025/次
- [TikTok 视频评论](https://okdata.online/zh/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`：$0.0025/次 · 每页约 50 条评论
- [TikTok 账号信息](https://okdata.online/zh/apis/tiktok/users/get/) `tiktok.users.get`：$0.0025/次

## 更多TikTok内容

- [TikTok API](https://okdata.online/zh/apis/tiktok/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么拉取 TikTok 创意中心热门广告，再到广告库里查某个品牌](https://okdata.online/zh/guides/tiktok-creative-center-top-ads/)
- [怎么按关键词批量采集 TikTok Shop 商品评价](https://okdata.online/zh/guides/tiktok-shop-product-reviews/)
- [TikTokApi 一直报 EmptyResponseException，有没有更稳的 TikTok 数据获取方式？](https://okdata.online/zh/answers/tiktokapi-emptyresponseexception/)
- [TikTok Research API 谁能申请？每天能调多少次？企业能用吗？](https://okdata.online/zh/answers/tiktok-research-api-access/)
- [有没有按次付费、能拿 TikTok 和 X（推特）公开数据的 API？](https://okdata.online/zh/answers/tiktok-x-pay-per-call-api/)
- [TikTok Display API 能读取别人账号的视频和评论吗？](https://okdata.online/zh/answers/tiktok-display-api-other-accounts/)
- [通过 API 拿 1000 条 TikTok 视频或评论要多少钱？](https://okdata.online/zh/answers/tiktok-api-cost-per-1000/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://stackoverflow.com/questions/78731820
- https://kinit.sk/when-research-apis-close-the-door/
- https://cybersecurityfordemocracy.org/issues-with-the-tiktok-research-api

更新于 2026-12-18
