网页版：https://okdata.online/zh/answers/xiaohongshu-vs-douyin-influencer-cost-per-view/

# 小红书达人比抖音达人便宜吗？按每千次曝光算一下

> 小红书达人报价通常比抖音低很多，但按每千次曝光算可能反过来。附星图、蒲公英各 40 位零食达人的实跑数据和算法。

**简短回答：**不一定，要拿报价除以达人平时的播放来比。okdata 可以搜星图（抖音）和蒲公英（小红书），每位达人都带人民币报价和近期作品的中位播放/阅读，算出每千次曝光的价格。我们各搜了 40 位零食达人：小红书报价中位数 300 元，抖音 7250 元；但折成每千次曝光，小红书 3286 元，抖音 279 元。两个平台各 2 页一共 $0.10。

做投放的人常有个印象：小红书达人便宜，几百块就能投一篇；抖音动辄几千上万。报价确实是这样，但你买的其实是曝光，两边达人平时能拿到的播放差得很远。

## 拿什么比

星图和蒲公英都公开了需要的数据：

| 平台 | 接口 | 能拿到 | 价格 |
|---|---|---|---|
| 抖音星图 | [星图达人搜索](/zh/apis/douyin/xingtu/creators/search/) | 粉丝、人民币报价、视频中位播放 | $0.005 |
| 小红书蒲公英 | [蒲公英达人搜索](/zh/apis/xiaohongshu/pgy/creators/search/) | 粉丝、人民币报价、笔记中位阅读 | $0.045 |

算法很简单：最低报价 ÷ 中位播放 × 1000，就是这篇合作如果表现跟他平时差不多，每千次曝光花多少钱。

## 实跑：80 位零食达人（2026 年 12 月 5 日）

用开源的 [china-kol-finder](https://github.com/okdataapi/china-kol-finder) 在两个平台各搜「零食」2 页，每边 40 位，4 次调用 $0.10：

| 40 位的中位数 | 小红书（蒲公英） | 抖音（星图） |
|---|---|---|
| 粉丝 | 8,607 | 319,051 |
| 最低报价 | 300 元 | 7,250 元 |
| 平时一条的曝光 | 91 次阅读 | 15,926 次播放 |
| 每千次曝光 | 3,286 元 | 279 元 |

小红书这批报价低，但阅读更低，折算下来每千次曝光是抖音的 12 倍左右。抖音内部也一样：百万粉以上的 6 位，每千次播放中位 126 元；10 万到 100 万粉的 27 位要 528 元。

要说明两点。一是两边搜出来的人群不同，小红书这批大多是几千粉的小号，所以这不是说小红书投放一定贵。二是一次小红书阅读和一次抖音播放价值不一样：看笔记的人常是在做购买决策，很多品牌愿意为它多付钱。关键是先按曝光对齐了再比，再决定一次曝光对你值多少。

## 换成你自己的品类

```bash
git clone https://github.com/okdataapi/china-kol-finder
cd china-kol-finder
export OKDATA_API_KEY=你的 key
python3 kolfinder.py --query 护肤 --pages 2
```

输出一张 CSV：粉丝、中位播放、最低报价、每千次曝光成本，按便宜排好。想比同量级的，加 `--followers 100k-1m` 这类粉丝区间。

新注册的账户一般自带 $0.20 试用额度，够这样搜好几轮。

## 用到的接口

- [抖音星图达人搜索](https://okdata.online/zh/apis/douyin/xingtu/creators/search/) `douyin.xingtu.creators.search`：$0.005/次 · 每页约 20 位达人
- [小红书蒲公英达人搜索](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/search/) `xiaohongshu.pgy.creators.search`：$0.045/次 · 每页约 20 位达人

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [有没有能拿达人数据和报价的 API？星图、蒲公英、花火怎么一起查](https://okdata.online/zh/answers/chinese-kol-data-rates-api/)
- [抖音、小红书达人报价多少钱？11 个品类的星图、蒲公英刊例价（2026 年 11 月）](https://okdata.online/zh/answers/douyin-xiaohongshu-influencer-rates-2026/)
- [抖音星图还是小红书蒲公英：我需要哪边的达人数据？](https://okdata.online/zh/answers/xingtu-vs-pgy-creator-data/)
- [怎么按粉丝区间和报价筛选抖音、小红书达人？](https://okdata.online/zh/answers/creator-shortlist-followers-price/)
- [能让 AI 智能体帮我筛选小红书、抖音的达人吗？](https://okdata.online/zh/answers/ai-agent-creator-shortlist/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-05）：

- https://okdata.online/answers/creator-shortlist-followers-price/

更新于 2026-12-05
