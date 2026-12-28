网页版：https://okdata.online/zh/answers/xingtu-vs-pgy-creator-data/

# 抖音星图还是小红书蒲公英：我需要哪边的达人数据？

> 星图管抖音视频达人，蒲公英管小红书笔记达人。两边的数据各包含什么、报价和触达怎么衡量、ID 怎么对接，以及各自的费用。

**简短回答：**看投放在哪个平台：抖音视频用星图，小红书笔记用蒲公英。两边的达人不同，口径也不同：星图给视频报价和播放中位数，蒲公英给图文、视频笔记报价和阅读中位数，价格都是元。在 okdata 上，星图一页 20 个达人 $0.005，蒲公英一页 20 个达人 $0.045。

两个平台都有官方的达人广场，品牌在上面找达人、下单：抖音是巨量星图，小红书是蒲公英。远看差不多，brief 里也常常笼统地写“要达人数据”，好像是一回事。其实不是。达人是不同的人，就算同一个人两边都入驻了，也是两份独立的资料、两个 ID、两套报价。买的东西也不同：一边是抖音视频，一边是小红书图文或视频笔记。触达的衡量方式也不一样。按投放平台选达人广场；只有 brief 同时覆盖两个平台时才两边都用，而且数字分列存放。

## 对比

| | 星图（抖音） | 蒲公英（小红书） |
|---|---|---|
| 买的是什么 | 植入视频和定制视频，以及其他合作形式 | 图文笔记和视频笔记 |
| 报价 | `rates`，单位元；搜索结果给两项，完整报价单用[星图达人报价](/zh/apis/douyin/xingtu/creators/rates/get/) | `rates`，单位元；搜索结果和[蒲公英达人详情](/zh/apis/xiaohongshu/pgy/creators/get/)都有 |
| 触达 | `median_views`：近 30 天播放中位数 | `median_views`：日常笔记阅读中位数 |
| 互动 | `engagement_rate`（近 30 天）、`median_engagements` | `median_engagements`；`engagement_rate` 为 null |
| 做预算的补充字段（`view=full`） | 预估播放、各类视频的预估 CPM、完播率、近 30 天涨粉 | 获赞与收藏、蒲公英的 CPM 预估、近 30 天合作笔记数、48 小时邀约回复率 |
| 搜索筛选 | 粉丝数、最低互动率、性别；按内容或昵称匹配 | 粉丝数、以图文或视频为主；按粉丝、互动、阅读或报价排序 |
| 达人 ID | 星图自己的编号；`account_id` 是抖音数字 uid | 就是小红书用户 ID |

## ID 怎么和内容数据对上

蒲公英的达人 ID 就是 24 位小红书用户 ID，[小红书博主笔记列表](/zh/apis/xiaohongshu/users/notes/list/)直接能用，再多一次调用就能读到他最近的笔记。星图要绕一下：星图达人 ID 只在星图接口里有效，`account_id` 是抖音的数字 uid，而抖音账号接口要的是 sec_uid。想读星图达人的视频，从他的某条视频链接或主页链接入手，做法见[怎么拿到 sec_uid](/zh/answers/douyin-sec-uid/)。

## 两个平台一起出名单的费用

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 星图搜索 3 页 | 3 | $0.015 |
| 蒲公英搜索 3 页 | 3 | $0.135 |
| 10 张星图报价单 | 10 | $0.45 |
| 10 个蒲公英达人详情 | 10 | $0.45 |
| 合计 | 26 | $1.05 |

## 示例：同一份 brief 两边都查

```python
import os, requests

API, H = "https://api.okdata.online", {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
band = {"query": "户外", "followers_min": 100000, "followers_max": 500000}

def get(path, **params):
    return requests.get(API + path, headers=H, params=params, timeout=60).json()["data"]["items"]

for c in get("/v1/douyin/search/xingtu_creators", **band):
    print("抖音", c["name"], c["followers"], c["median_views"], [(r["type"], r["price"]) for r in c["rates"] or []])
for c in get("/v1/xiaohongshu/search/pgy_creators", **band):
    print("小红书", c["name"], c["followers"], c["median_views"], [(r["type"], r["price"]) for r in c["rates"] or []])
```

别拿 `median_views` 把两份名单混在一起排序：抖音视频的播放和小红书笔记的阅读不是同一个口径。

## 限制

- 两边给的都是标价，实际付多少在星图或蒲公英下单时结算。
- 受众画像和历史合作订单都留在各自的后台。
- 没入驻达人广场的达人，在里面自然搜不到。这类达人要靠内容搜索再查作者，见[找小红书 KOL](/zh/answers/xiaohongshu-find-kol-creators/)。逐个字段的解释见[星图报价单的价格含义](/zh/answers/xingtu-rate-card-prices/)和[蒲公英图文和视频笔记报价](/zh/answers/pgy-creator-price-image-video/)。B 站的花火，以及同一个关键词在三个平台上的对比，见[达人数据和报价的 API：星图、蒲公英、花火](/zh/answers/chinese-kol-data-rates-api/)。

## 用到的接口

- [抖音星图达人搜索](https://okdata.online/zh/apis/douyin/xingtu/creators/search/) `douyin.xingtu.creators.search`：$0.005/次 · 每页约 20 位达人
- [小红书蒲公英达人搜索](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/search/) `xiaohongshu.pgy.creators.search`：$0.045/次 · 每页约 20 位达人
- [抖音星图达人报价](https://okdata.online/zh/apis/douyin/xingtu/creators/rates/get/) `douyin.xingtu.creators.rates.get`：$0.045/次
- [小红书蒲公英达人详情](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/get/) `xiaohongshu.pgy.creators.get`：$0.045/次

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [能让 AI 智能体帮我筛选小红书、抖音的达人吗？](https://okdata.online/zh/answers/ai-agent-creator-shortlist/)
- [有没有能拿达人数据和报价的 API？星图、蒲公英、花火怎么一起查](https://okdata.online/zh/answers/chinese-kol-data-rates-api/)
- [怎么按粉丝区间和报价筛选抖音、小红书达人？](https://okdata.online/zh/answers/creator-shortlist-followers-price/)
- [怎么找某个领域的小红书博主，并拿到他们的粉丝数？](https://okdata.online/zh/answers/xiaohongshu-find-kol-creators/)
- [小红书蒲公英的达人数据和报价有 API 吗？](https://okdata.online/zh/answers/xiaohongshu-pgy-creator-data-api/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

- [巨量星图 (Xingtu), Douyin's official creator marketing platform](https://www.xingtu.cn/) (读取于 2026-11-12)
- [小红书蒲公英: Xiaohongshu's official platform for creator and live-stream partnerships](https://pgy.xiaohongshu.com/) (读取于 2026-11-12)

这个问题出现过的地方（读取于 2026-11-12）：

- https://www.feishu.cn/content/7300803868723167234
- https://hashmeta.com/blog/xiaohongshu-influencer-pricing-complete-rate-card-guide-for-brands/

更新于 2026-12-12
