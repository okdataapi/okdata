网页版：https://okdata.online/zh/answers/douyin-account-followers-likes/

# 怎么用 API 查抖音账号的粉丝数和获赞总数？

> 用主页链接或 sec_uid 查询任意公开抖音账号的粉丝数、关注数、获赞总数、作品数、简介和认证信息，按账号计费。

**简短回答：**用主页链接、v.douyin.com 分享短链或 sec_uid 调 okdata 的抖音账号信息接口，返回粉丝数、关注数、获赞总数、作品数、简介和认证，每个账号 $0.0025。每周跟踪 30 个竞品账号，一年共 $3.90。

品牌想每周出一张表，包括自己的抖音号和 29 个竞品：粉丝数、获赞总数、各自发了多少条视频。达人合作团队在提案前，要给 300 个达人补上同样的数字。主页爬虫在抖音改用户接口时就会失效，而且同时发太多请求，常常直接返回 400。每个账号调一次账号信息接口，这些数字就全有了。

## 接口

[抖音账号信息](/zh/apis/douyin/users/get/)接受 `url`（`douyin.com/user/...` 链接或 v.douyin.com 分享短链）或 `id`（sec_uid）。返回：

- `followers` 粉丝数、`following` 关注数；
- `likes`：账号所有视频获得的点赞总数（获赞）；
- `posts`：作品数；
- `name` 昵称、`username`（抖音号）、`bio` 简介、`avatar_url` 头像、`verified` 认证；
- 加 `view=full` 时，`ext` 里有主页的 IP 属地、认证说明，以及抖音提供时的数字 uid。

返回的 `id` 就是 sec_uid，存下来，之后再查或者调[账号作品列表](/zh/apis/douyin/users/videos/list/)都用它。

## 费用

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 1 个账号 | 1 | $0.0025 |
| 300 个达人，查一次 | 300 | $0.75 |
| 30 个账号每周一次，一年 | 1,560 | $3.90 |

## 批量脚本

```python
import os, time, requests

API = "https://api.okdata.online/v1/douyin/get/user"
HEAD = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
links = ["https://www.douyin.com/user/MS4wLjABAAAA...", "https://v.douyin.com/iAbCdEf/"]

for link in links:
    while True:
        r = requests.get(API, headers=HEAD, params={"url": link, "fields": "id,name,followers,likes,posts"}, timeout=60)
        if r.status_code != 429:
            break
        time.sleep(int(r.json().get("retry_after_seconds") or 1))
    print(r.json()["data"]["item"])
```

请求速度超过 key 的频率限制时，会收到 429 和 `retry_after_seconds`，不扣费；放慢速度，不要在循环里狂发重试。

## 粉丝增长

抖音只展示当天的粉丝数。想画增长曲线，就每周存一次快照并记下日期。没有查询历史粉丝数的接口。

## 限制

- 只能查公开账号。被封或已注销的账号返回 `not_found`，这次调用照常计费。
- 视频和评论里的作者信息，抖音不提供粉丝数；粉丝数要从账号信息里查。
- 没有粉丝画像和商业报价。这些在面向广告主的巨量星图里。

## 其他选择

只看几个账号，用 App 就行。真要下单合作时，星图更合适，它有报价和粉丝画像。抖音开放平台可以拿到授权了你应用的账号的资料。要在某个领域里给大量达人排序，可以看[达人发现方案](/zh/solutions/creator-discovery/)。

## 用到的接口

- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) `douyin.users.get`：$0.0025/次
- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [扣子（Coze）或 Dify 工作流里，怎么不用 Cookie 拿到抖音、小红书数据？](https://okdata.online/zh/answers/coze-dify-douyin-xiaohongshu-data/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [怎么从主页链接拿到抖音用户的 sec_uid？](https://okdata.online/zh/answers/douyin-sec-uid/)
- [怎么用 AI 每天自动生成竞品在小红书、抖音的发布日报？](https://okdata.online/zh/answers/ai-competitor-daily-report/)
- [每天盯 50 个竞品账号的更新，要花多少钱？](https://okdata.online/zh/answers/competitor-accounts-tracking-cost/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/WhiteSevs/TamperMonkeyScript/issues/142

更新于 2026-11-12
