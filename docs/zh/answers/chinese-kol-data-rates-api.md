网页版：https://okdata.online/zh/answers/chinese-kol-data-rates-api/

# 有没有能拿达人数据和报价的 API？星图、蒲公英、花火怎么一起查

> 抖音星图、小红书蒲公英、B 站花火都列着达人的粉丝、日常播放或阅读和报价。三个后台不用分别登录，用一个 key 一起搜；附同一个关键词「咖啡」三个平台的实跑结果和价格。

**简短回答：**有。抖音、小红书、B 站的达人报价分别挂在三个官方商单平台上：抖音星图、小红书蒲公英、B 站花火，都要企业认证账号才能登录。okdata 用一个 key 就能搜这三个平台，返回每位达人的粉丝、互动、日常播放或阅读和各项报价（元）。一页约 20 位，星图 $0.005，蒲公英 $0.045，花火 $0.028。

做达人投放，比价往往要开三个后台：抖音达人去星图看，小红书去蒲公英，B 站去花火。每个后台都要企业认证账号，各登各的，筛选条件和导出格式也各不一样。想把三边的达人放进同一张表里比，或者让 Claude、Cursor 这类 AI 工具直接帮你筛，就得用接口。品牌方、代理公司，还有替海外品牌做方案的出海服务商，都会碰到这件事。

## 三个平台各列了什么

| 平台 | 商单平台 | 列出的数据 | 搜索（一页约 20 位） | 单个达人 |
|---|---|---|---|---|
| 抖音 | 星图 | 粉丝、近 30 天互动率、播放中位数，植入视频和定制视频报价 | [抖音星图达人搜索](/zh/apis/douyin/xingtu/creators/search/)，$0.005 | [达人详情](/zh/apis/douyin/xingtu/creators/get/)、[粉丝画像](/zh/apis/douyin/xingtu/creators/audience/get/) |
| 小红书 | 蒲公英 | 粉丝、日常笔记的阅读和互动中位数，图文笔记和视频笔记报价 | [小红书蒲公英达人搜索](/zh/apis/xiaohongshu/pgy/creators/search/)，$0.045 | [达人详情](/zh/apis/xiaohongshu/pgy/creators/get/)、[粉丝画像](/zh/apis/xiaohongshu/pgy/creators/audience/get/) |
| B 站 | 花火 | 粉丝、互动率、内容标签，植入视频、定制视频和动态报价 | [花火达人搜索](/zh/apis/bilibili/huahuo/creators/search/)，$0.028 | [花火达人详情](/zh/apis/bilibili/huahuo/creators/get/)（含粉丝画像） |

三个搜索都是传一个关键词，再限定粉丝区间。返回的字段名是统一的英文（`followers`、`median_views`、`engagement_rate`、`rates`），每项报价带类型（如 `integrated_video` 植入视频、`image_note` 图文笔记）、价格和币种（人民币）。

## 同一个关键词「咖啡」，三个平台实跑

2026 年 12 月 12 日，我们在三个平台都搜了「咖啡」，粉丝限定 10 万到 100 万，各取第一页 20 位。三次调用共 $0.078。

| 平台 | 主要报价中位数 | 中间一半 | 另一种报价中位数 | 日常播放或阅读 | 每千次播放或阅读 |
|---|---|---|---|---|---|
| 抖音星图 | 植入视频 1 万元 | 6,000～17,175 元 | 定制视频 12,500 元 | 播放 41,548 | 291 元 |
| 小红书蒲公英 | 图文笔记 5,000 元 | 4,375～8,475 元 | 视频笔记 7,650 元 | 阅读 5,602（11 位） | 1,012 元（11 位） |
| B 站花火 | 植入视频 3,700 元 | 1,200～5,000 元 | 定制视频 7,850 元 | 搜索结果里没有 | 无 |

「日常播放或阅读」先取每位达人自己的中位数，再取全部达人的中位数；每千次的成本也是先按人算、再取中位数。蒲公英这 20 位里只有 11 位显示阅读数据，后两列按这 11 位算。

## 几个看点

- **同一个类目、差不多的体量，三个价。** 花火植入视频 3,700 元，蒲公英图文笔记 5,000 元，星图植入视频 1 万元。
- **按触达算，小红书比抖音贵，但读者也更活跃。** 每千次阅读 1,012 元，抖音每千次播放 291 元；不过小红书典型达人的笔记每 100 次阅读有 11.5 个赞、收藏和评论，抖音每 100 次播放只有 1.4 个。
- **同一页里差得离谱。** 抖音 19 位标了植入价的达人，每千次播放从 5.7 元到 7,895 元。只看粉丝数说明不了多少，要看播放中位数。
- **关键词匹配比较宽。** 抖音 20 位里有 14 位的分类带「咖啡品鉴」；蒲公英 20 位里 19 位标的是「美食」；花火排在前面的是生活、日常类 UP 主（9 位），另有 4 位美食、2 位游戏。入围前先看分类。

## 一个脚本搜三个平台

```python
import os, statistics, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
SEARCHES = {  # 平台：(接口路径, 比较哪种报价, 粉丝区间)
    "抖音星图": ("/v1/douyin/search/xingtu_creators", "integrated_video",
                 {"followers_min": 100000, "followers_max": 1000000}),
    "小红书蒲公英": ("/v1/xiaohongshu/search/pgy_creators", "image_note",
                     {"followers_min": 100000, "followers_max": 1000000}),
    "B站花火": ("/v1/bilibili/huahuo/creators/search", "integrated_video",
                {"min_followers": 100000, "max_followers": 1000000}),
}

for market, (path, post_type, size) in SEARCHES.items():
    body = requests.get(API + path, headers=H, timeout=60, params={"query": "咖啡", **size}).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{market}: {body['code']}: {body['message']}")
    creators = body["data"]["items"]
    prices = [r["price"] for c in creators for r in c.get("rates") or []
              if r["type"] == post_type and r.get("price")]
    print(f"{market}：{len(creators)} 位达人，{post_type} 报价中位数 ¥{statistics.median(prices):,.0f}")
```

要下一页就再调一次，把上次返回的 `page.next_cursor` 作为 `cursor` 传进去。接上 [MCP 服务](/zh/mcp/)后，在 Claude、Cursor 里一句话就能跑：「在星图、蒲公英、花火上找 10 万到 100 万粉的咖啡达人，比较各自的报价中位数。」

## 下单前再看两样

- **粉丝画像。** 返回粉丝的性别、年龄、城市和兴趣分布：[抖音](/zh/apis/douyin/xingtu/creators/audience/get/)每位 $0.005，[小红书](/zh/apis/xiaohongshu/pgy/creators/audience/get/)每位 $0.045；B 站的[花火达人详情](/zh/apis/bilibili/huahuo/creators/get/)里就带画像，每位 $0.016。
- **更大的样本。** 抖音、小红书 11 个品类的刊例价见[抖音、小红书达人报价多少钱](/zh/answers/douyin-xiaohongshu-influencer-rates-2026/)，B 站 7 个分区见[B 站 UP 主商单报价多少钱](/zh/answers/bilibili-creator-rates-2026/)。

微博和快手的达人可以用[微博用户搜索](/zh/apis/weibo/users/search/)和[快手用户搜索](/zh/apis/kuaishou/users/search/)找，能看到粉丝数，但没有报价；做法见[怎么找某个领域的微博博主](/zh/answers/weibo-find-kols-in-niche/)。

## 局限

- 这些是刊例价。最后在各平台里谈、在各平台里付，按各自的规则走。
- 每个数字都来自某一天一次搜索的第一页，不是所有达人的随机样本。
- 抖音的播放、小红书的阅读、B 站的播放口径不同，先在同一个平台里比。
- 只有入驻了商单平台的达人才搜得到。粉丝画像是比例（性别、年龄、城市），不是粉丝名单；也没有联系方式，下单走平台。

新注册的账户一般自带 $0.20 试用额度。

## 用到的接口

- [抖音星图达人搜索](https://okdata.online/zh/apis/douyin/xingtu/creators/search/) `douyin.xingtu.creators.search`：$0.005/次 · 每页约 20 位达人
- [抖音星图达人资料](https://okdata.online/zh/apis/douyin/xingtu/creators/get/) `douyin.xingtu.creators.get`：$0.005/次
- [抖音星图达人粉丝画像](https://okdata.online/zh/apis/douyin/xingtu/creators/audience/get/) `douyin.xingtu.creators.audience.get`：$0.005/次
- [小红书蒲公英达人搜索](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/search/) `xiaohongshu.pgy.creators.search`：$0.045/次 · 每页约 20 位达人
- [小红书蒲公英达人详情](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/get/) `xiaohongshu.pgy.creators.get`：$0.045/次
- [小红书蒲公英达人粉丝画像](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/audience/get/) `xiaohongshu.pgy.creators.audience.get`：$0.045/次
- [B 站花火 UP 主搜索](https://okdata.online/zh/apis/bilibili/huahuo/creators/search/) `bilibili.huahuo.creators.search`：$0.028/次 · 每页约 20 位达人
- [B 站花火 UP 主商业资料](https://okdata.online/zh/apis/bilibili/huahuo/creators/get/) `bilibili.huahuo.creators.get`：$0.016/次
- [B 站花火 UP 主榜单](https://okdata.online/zh/apis/bilibili/huahuo/creators/rankings/) `bilibili.huahuo.creators.rankings`：$0.016/次 · 每页约 50 位达人

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [B 站 UP 主商单报价多少钱？花火 7 个分区的植入、定制刊例价（2026 年 12 月）](https://okdata.online/zh/answers/bilibili-creator-rates-2026/)
- [怎么找某个领域的小红书博主，并拿到他们的粉丝数？](https://okdata.online/zh/answers/xiaohongshu-find-kol-creators/)
- [小红书蒲公英的达人数据和报价有 API 吗？](https://okdata.online/zh/answers/xiaohongshu-pgy-creator-data-api/)
- [抖音、小红书达人报价多少钱？11 个品类的星图、蒲公英刊例价（2026 年 11 月）](https://okdata.online/zh/answers/douyin-xiaohongshu-influencer-rates-2026/)
- [抖音星图还是小红书蒲公英：我需要哪边的达人数据？](https://okdata.online/zh/answers/xingtu-vs-pgy-creator-data/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-12）：

- https://www.ciw.news/p/chinese-influencer-platforms
- https://www.hicom-asia.com/kol-marketing-in-china/

更新于 2026-12-12
