网页版：https://okdata.online/zh/answers/xingtu-creator-rates-bulk/

# 怎么批量查抖音星图达人报价？

> 手上有一批抖音达人名单，想一次查清他们在巨量星图上的植入视频和定制视频报价（元），不用逐个打开主页。做法、费用和代码。

**简短回答：**用 okdata 按昵称在星图里搜每个达人，结果已经带植入视频和定制视频报价（元），每次搜索 $0.005；要完整报价单的，再按星图 ID 查，每人 $0.045。60 个达人两步都做，共 $3.00。

周一接到需求：客户团队自己挑了 60 个抖音达人，要在周三前拿到报价。一个个打开星图主页抄价格，基本要搭进去一整天，下周价格一变又得重来。每个达人调两次接口，几分钟就能把报价整理成表，客户签约当天早上再跑一遍也不费事。

## 每个达人两步

1. **先在星图里找到人。** 用[抖音星图达人搜索](/zh/apis/douyin/xingtu/creators/search/)，`search_by=name` 按昵称匹配。每条结果已经带粉丝数、近 30 天互动率、播放中位数，以及植入视频和定制视频的报价。只是粗算预算的话，这一步通常就够了。
2. **再拉完整报价单。** 对真正要提案的达人，调[抖音星图达人报价](/zh/apis/douyin/xingtu/creators/rates/get/)，传第一步拿到的星图达人 ID，返回达人在星图上列出的每种合作方式、价格（元）、现在是否接单，以及结算方式。

星图达人 ID 和抖音号、sec_uid 都不是一回事。除非上次跑的时候把 ID 存下来了，否则都得先搜一次。

## 费用

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 60 个达人按昵称搜索 | 60 | $0.30 |
| 60 份完整报价单 | 60 | $2.70 |
| 合计 | 120 | $3.00 |

手上没有现成名单、要在某个领域里挑人的话，按内容搜一页能拿到 20 个达人和他们的主要报价，每页 $0.005，看 1000 个达人花 $0.25。常见的做法是先宽搜，最后只给入围的 20 个人拉完整报价单。

## 代码

```python
import csv, os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

rows = []
for name in ["达人昵称A", "达人昵称B"]:          # 换成你的名单
    hits = get("/v1/douyin/search/xingtu_creators", query=name, search_by="name")["items"]
    if not hits:
        rows.append({"name": name, "status": "星图未找到"})
        continue
    c = hits[0]                                  # 重名时对一下粉丝数
    card = get("/v1/douyin/get/xingtu_creator_rate", id=c["id"])["item"]
    for r in card["rates"]:
        rows.append({"name": c["name"], "followers": c["followers"], "work": r["name"],
                     "price_cny": r["price"], "open": r["available"]})

with open("xingtu_rates.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=["name", "followers", "work", "price_cny", "open", "status"])
    w.writeheader()
    w.writerows(rows)
```

## 要注意的地方

- **星图上的是刊例价。** 平台服务费、折扣和打包价都在星图下单时结算，最终成交价可能不一样。
- **不是每个达人都入驻了星图。** 没入驻或没开通商单的搜不到，单独标出来，走别的渠道联系。
- **某类合作暂停接单。** `available` 为 false，表示达人列了这项合作，但现在不接。
- **重名。** 先对粉丝数和头像，别直接用第一条。
- **粉丝画像要另查一次。** 报价里没有粉丝的性别、年龄和地域，用[星图达人粉丝画像](/zh/apis/douyin/xingtu/creators/audience/get/)按星图 ID 查，每人 $0.005。历史商单还是要在星图后台看：星图的作品数据里，商单和日常视频不做区分。
- 请求到了平台的调用，失败也照常计费；参数错误这类被拦下的不扣费，见[错误码说明](/zh/docs/errors/)。

## 其他做法

有星图广告主账号的话，后台自带的筛选和导出就是官方途径，签约前要看的粉丝画像也在里面。巨量引擎商业开放平台也有星图接口，但只对星图客户开放，给的是自己发布的任务和订单的数据（任务和订单列表、投后报表和受众），不能搜别的达人，也不给报价。MCN 机构可以直接报价，打包合作常常低于刊例价。会员制数据平台不用写代码，也能按类目看达人榜单。名单长、要反复报价，或者要把报价接进自己的表格和 Agent，用接口更省事。想从零开始找新达人，看[找博主](/zh/solutions/creator-discovery/)。

## 用到的接口

- [抖音星图达人搜索](https://okdata.online/zh/apis/douyin/xingtu/creators/search/) `douyin.xingtu.creators.search`：$0.005/次 · 每页约 20 位达人
- [抖音星图达人报价](https://okdata.online/zh/apis/douyin/xingtu/creators/rates/get/) `douyin.xingtu.creators.rates.get`：$0.045/次
- [抖音星图达人粉丝画像](https://okdata.online/zh/apis/douyin/xingtu/creators/audience/get/) `douyin.xingtu.creators.audience.get`：$0.005/次

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [抖音星图达人数据有接口吗？官方开放平台和第三方各能拿到什么](https://okdata.online/zh/answers/xingtu-creator-data-api/)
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

这个问题出现过的地方（读取于 2026-11-12）：

- https://www.feishu.cn/content/7300803868723167234

更新于 2026-12-15
