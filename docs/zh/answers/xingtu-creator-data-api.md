网页版：https://okdata.online/zh/answers/xingtu-creator-data-api/

# 抖音星图达人数据有接口吗？官方开放平台和第三方各能拿到什么

> 巨量星图的达人报价、粉丝画像和传播数据：官方开放平台给谁、给什么；不登录星图后台，怎么用接口按内容或昵称搜达人、查报价和粉丝画像。附实跑结果、费用和代码。

**简短回答：**有，分两种。官方的巨量引擎商业开放平台只对星图客户开放，给的是自己发布的任务和订单的投后数据，不能搜别的达人，也不给报价。okdata 读的是星图达人广场展示给品牌方的数据：按内容或昵称搜达人，一页 20 个、$0.005，带粉丝数、近 30 天互动率、播放中位数和植入、定制视频报价（元）；一个达人的粉丝画像 $0.005，完整报价单 $0.045。

一家露营装备品牌准备在年货节前投一批抖音达人。投放同事在星图后台搜人、截图，再把粉丝数和报价抄进表格，等名单定下来，有一半数字已经变了。老板想让内部的 Agent 每周自动刷新这份名单，第一个问题就是：星图有没有能直接调用的接口？

## 抖音和巨量星图官方提供什么

- **星图后台。** 品牌方用星图账号登录达人广场，可以搜达人、看报价和粉丝画像、下单。这是官方途径，但数据都在网页里。
- **巨量引擎商业开放平台的星图接口。** 只面向星图客户，开放的是「客户在巨量星图平台发布任务后的效果数据」：任务列表、任务订单列表、订单投后分析报表、订单投后受众报表和投后线索。要用星图客户账号授权，管的是你自己已经发出去的任务，不能搜别的达人，也不给达人报价。
- **抖音开放平台的「星图数据」。** 抖音开放平台以前有「星图达人指数」「星图达人热榜」几篇接口文档，2026 年 12 月 15 日打开都显示页面不存在。

所以，下单之前按话题搜达人、比报价、看粉丝画像，再把数据放进自己的表格或 Agent，官方接口做不到。要么从后台手动导，要么走第三方接口。

## 第三方接口能查什么

| 想要 | 接口 | 价格 |
|---|---|---|
| 按内容或昵称搜达人，带粉丝数、近 30 天互动率、播放中位数和植入、定制视频报价 | [抖音星图达人搜索](/zh/apis/douyin/xingtu/creators/search/) | 一页 $0.005 |
| 一个达人的完整报价单 | [抖音星图达人报价](/zh/apis/douyin/xingtu/creators/rates/get/) | $0.045 |
| 粉丝画像：性别、年龄、省份、城市、城市等级、兴趣、八大人群、消费品类和客单价 | [抖音星图达人粉丝画像](/zh/apis/douyin/xingtu/creators/audience/get/) | $0.005 |
| 近 30 或 90 天的播放中位数、互动率、完播率，以及预期千次播放成本和单次互动成本 | [抖音星图达人传播数据](/zh/apis/douyin/xingtu/creators/metrics/) | $0.005 |
| 星图指数，以及传播、种草、转化、合作、性价比五项分数 | [抖音星图达人星图指数](/zh/apis/douyin/xingtu/creators/scores/get/) | $0.009 |

搜索结果里的 `id` 就是星图达人 ID，后面几个接口都用它。

## 实跑：搜「露营」

12 月 15 日凌晨按内容搜「露营」，第一页 20 位达人，粉丝从 11.4 万到 231.7 万。前 5 位的植入视频报价和播放中位数：

| | 粉丝 | 植入视频报价（元） | 播放中位数 | 每千次播放的植入报价（元） |
|---|---|---|---|---|
| 第 1 位 | 213.1 万 | 160,000 | 698.1 万 | 22.9 |
| 第 2 位 | 27.7 万 | 12,800 | 1.3 万 | 984.9 |
| 第 3 位 | 32.2 万 | 18,800 | 11.9 万 | 157.5 |
| 第 4 位 | 23.5 万 | 3,000 | 10.6 万 | 28.3 |
| 第 5 位 | 75.8 万 | 28,800 | 4.9 万 | 589.2 |

报价最贵的第 1 位，折算到每千次播放反而最便宜；第 2 位粉丝只有它的约八分之一，每千次播放的价格却高 40 多倍。只看粉丝数和报价容易选错，播放中位数要一起看。

再查第 1 位的粉丝画像：女性占 66.4%，31～40 岁最多（39.4%），一线城市占 27.5%，八大人群里小镇青年最多（21.8%），客单价 0～50 元的最多（31.2%）。

## 费用

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 3 个话题各搜 2 页 | 6 | $0.03 |
| 入围的 30 人查粉丝画像 | 30 | $0.15 |
| 其中 10 人查完整报价单 | 10 | $0.45 |
| 合计 | 46 | $0.63 |

## 代码

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

found = get("/v1/douyin/search/xingtu_creators", query="露营", search_by="content")["items"]
for c in found[:5]:
    plug = next((r["price"] for r in c["rates"] or [] if r["type"] == "integrated_video"), None)
    per_k = plug and c["median_views"] and round(plug / c["median_views"] * 1000, 1)
    print(c["name"], c["followers"], plug, "每千次播放:", per_k)

fans = get("/v1/douyin/get/xingtu_creator_audience", id=found[0]["id"])["item"]
print({g["name"]: round(g["share"], 3) for g in fans["gender"]})
```

## 需要知道的限制

- **报价是刊例价。** 平台服务费、折扣和打包价都在星图下单时结算，最终成交价可能不一样。
- **只有入驻星图的达人才有数据。** 没入驻或没开通商单的达人搜不到。
- **商单不单独标注。** [星图达人作品表现](/zh/apis/douyin/xingtu/creators/videos/list/)里商单和日常视频混在一起，历史合作还要在星图后台看。
- **画像是星图的统计。** 粉丝画像带 `measured_at`，占比按所列各段的合计算。
- **只读数据。** 不登录你的星图账号，不能发任务，也不能下单。

## 其他做法

有星图账号的话，后台的筛选、导出和下单就是官方途径；已经发出去的任务，投后数据用巨量引擎商业开放平台的接口拉。MCN 机构可以直接报价，打包合作常常低于刊例价。会员制数据平台不用写代码，也能按类目看达人榜单。一批达人要批量查报价，见[怎么批量查抖音星图达人报价](/zh/answers/xingtu-creator-rates-bulk/)；星图和蒲公英怎么选，见[星图还是蒲公英](/zh/answers/xingtu-vs-pgy-creator-data/)；抖音、小红书、B 站一起搜，见[星图、蒲公英、花火怎么一起查](/zh/answers/chinese-kol-data-rates-api/)。通过 [MCP](/zh/mcp/)，在 Claude、Cursor 里也能直接用中文让 AI 跑同样的搜索。

## 用到的接口

- [抖音星图达人搜索](https://okdata.online/zh/apis/douyin/xingtu/creators/search/) `douyin.xingtu.creators.search`：$0.005/次 · 每页约 20 位达人
- [抖音星图达人报价](https://okdata.online/zh/apis/douyin/xingtu/creators/rates/get/) `douyin.xingtu.creators.rates.get`：$0.045/次
- [抖音星图达人粉丝画像](https://okdata.online/zh/apis/douyin/xingtu/creators/audience/get/) `douyin.xingtu.creators.audience.get`：$0.005/次
- [抖音星图达人传播数据](https://okdata.online/zh/apis/douyin/xingtu/creators/metrics/) `douyin.xingtu.creators.metrics`：$0.005/次
- [抖音星图达人星图指数](https://okdata.online/zh/apis/douyin/xingtu/creators/scores/get/) `douyin.xingtu.creators.scores.get`：$0.009/次
- [抖音星图达人作品表现](https://okdata.online/zh/apis/douyin/xingtu/creators/videos/list/) `douyin.xingtu.creators.videos.list`：$0.005/次 · 每页约 20 条视频

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [怎么批量查抖音星图达人报价？](https://okdata.online/zh/answers/xingtu-creator-rates-bulk/)
- [有没有能拿达人数据和报价的 API？星图、蒲公英、花火怎么一起查](https://okdata.online/zh/answers/chinese-kol-data-rates-api/)
- [抖音、小红书达人报价多少钱？11 个品类的星图、蒲公英刊例价（2026 年 11 月）](https://okdata.online/zh/answers/douyin-xiaohongshu-influencer-rates-2026/)
- [抖音星图还是小红书蒲公英：我需要哪边的达人数据？](https://okdata.online/zh/answers/xingtu-vs-pgy-creator-data/)
- [怎么按粉丝区间和报价筛选抖音、小红书达人？](https://okdata.online/zh/answers/creator-shortlist-followers-price/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

- [巨量引擎商业开放平台：巨量星图](https://open.oceanengine.com/labels/13/docs/1696710606442496) (读取于 2026-12-15)
- [巨量星图 (Xingtu), Douyin's official creator marketing platform](https://www.xingtu.cn/) (读取于 2026-12-15)

这个问题出现过的地方（读取于 2026-11-12）：

- https://open.oceanengine.com/labels/13/docs/1696710606442496
- https://www.xingtu.cn/help-center/author/113055

更新于 2026-12-15
