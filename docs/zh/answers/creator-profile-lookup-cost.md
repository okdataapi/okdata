网页版：https://okdata.online/zh/answers/creator-profile-lookup-cost/

# 批量查 1000 个博主的粉丝数要多少钱？

> 批量查询 TikTok、X、抖音、微博、小红书 1000 个博主的粉丝、获赞和简介分别多少钱，表格到结果的脚本，以及怎么避免同一个博主重复付费。

**简短回答：**在 okdata 上查一个博主就是一次调用，所以 1000 个博主在 X 上是 $2.50，TikTok $2.50，抖音 $2.50，微博 $2.50，小红书 $22.00。每次返回粉丝数、获赞、作品数、简介和认证（以平台展示为准）；账号已注销的返回 not_found，也照常计费。

常见场景是这样的：客户发来一份投放 brief，附了一张几个月前整理的博主表，1000 个账号，要先按最新粉丝数分好档位再去建联。查博主信息是单对象接口，一次查一个，账很好算。

## 每 1000 个博主的费用

| 平台 | 接口 | 每个博主 | 1000 个 | 用什么定位博主 |
|---|---|---|---|---|
| X | [X 账号信息](/zh/apis/x/users/get/) | $0.0025 | $2.50 | 用户名 |
| TikTok | [TikTok 账号信息](/zh/apis/tiktok/users/get/) | $0.0025 | $2.50 | 用户名 |
| 抖音 | [抖音账号信息](/zh/apis/douyin/users/get/) | $0.0025 | $2.50 | sec_uid 或主页链接 |
| 微博 | [微博账号信息](/zh/apis/weibo/users/get/) | $0.0025 | $2.50 | 用户 ID |
| 小红书 | [小红书博主信息](/zh/apis/xiaohongshu/users/get/) | $0.022 | $22.00 | 用户 ID 或主页链接 |

一份混合名单，400 个 TikTok、300 个抖音、300 个小红书，合计 $8.35。作为参照，X 官方 API 在[价格页](https://docs.x.com/x-api/getting-started/pricing)上标的是每查一个用户 0.010 美元（2026 年 11 月），1000 个约 10 美元。

## 从表格到粉丝数

```python
import csv, os, requests

URL = "https://api.okdata.online/v1/tiktok/get/user"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

with open("handles.csv") as f, open("followers.csv", "w", newline="") as out:
    writer = csv.writer(out)
    writer.writerow(["handle", "followers", "likes", "posts", "verified"])
    for (handle,) in csv.reader(f):
        body = requests.get(URL, headers=H, params={"username": handle}, timeout=60).json()
        if body["code"] == "not_found":      # 已注销或改名：照常计费，跳过即可
            continue
        if body["code"] != "ok":
            raise RuntimeError(f"{handle}: {body['code']} {body['message']}")
        a = body["data"]["item"]
        writer.writerow([handle, a["followers"], a["likes"], a["posts"], a["verified"]])
```

## 怎么少花

- 粉丝数变化慢。用来分档的话，一个月复查一次足够，缓存下来的结果不花钱。
- 如果是在找新博主，搜索结果里已经带作者粉丝数，只给入围的那几十个查完整资料。
- 平台不展示的字段返回 null，`meta.unavailable` 会写明是哪几个。

## 什么时候换别的工具

星图、蒲公英这类达人交易平台，会给广告主看粉丝画像和报价，这些在公开主页上看不到。真到下单那一步，用它们。只是想把各平台的公开数据汇到一张表里，上面这些查询就够了；入围名单怎么筛，可以看[找博主](/zh/solutions/creator-discovery/)。

## 用到的接口

- [TikTok 账号信息](https://okdata.online/zh/apis/tiktok/users/get/) `tiktok.users.get`：$0.0025/次
- [X 账号信息](https://okdata.online/zh/apis/x/users/get/) `x.users.get`：$0.0025/条 · 每次最多 $0.25
- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) `douyin.users.get`：$0.0025/次
- [微博账号信息](https://okdata.online/zh/apis/weibo/users/get/) `weibo.users.get`：$0.0025/次
- [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`：$0.022/次

## 更多TikTok内容

- [TikTok API](https://okdata.online/zh/apis/tiktok/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么拉取 TikTok 创意中心热门广告，再到广告库里查某个品牌](https://okdata.online/zh/guides/tiktok-creative-center-top-ads/)
- [怎么按关键词批量采集 TikTok Shop 商品评价](https://okdata.online/zh/guides/tiktok-shop-product-reviews/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [有没有按次付费、能拿 TikTok 和 X（推特）公开数据的 API？](https://okdata.online/zh/answers/tiktok-x-pay-per-call-api/)
- [怎么用 AI 每天自动生成竞品在小红书、抖音的发布日报？](https://okdata.online/zh/answers/ai-competitor-daily-report/)
- [扣子（Coze）或 Dify 工作流里，怎么不用 Cookie 拿到抖音、小红书数据？](https://okdata.online/zh/answers/coze-dify-douyin-xiaohongshu-data/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)

## 资料来源

- [okdata 文档：计费](https://okdata.online/zh/docs/billing/) (读取于 2026-11-12)

更新于 2026-11-12
