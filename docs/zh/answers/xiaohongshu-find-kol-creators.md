网页版：https://okdata.online/zh/answers/xiaohongshu-find-kol-creators/

# 怎么找某个领域的小红书博主，并拿到他们的粉丝数？

> 从蒲公英和关键词搜索出发，整理某个领域的小红书博主候选名单，每人带粉丝数、阅读中位数和报价。步骤和费用。

**简短回答：**先用 okdata 在小红书的达人广场蒲公英里按领域搜，每页 20 个达人，带粉丝数、阅读中位数和图文、视频笔记报价，$0.045。没入驻蒲公英的博主，用关键词搜笔记找到作者再查主页。蒲公英 5 页、笔记搜索 5 次、查 40 个作者主页，共 $1.33。

一个新的户外品牌，想在找代理商之前，先自己摸出 20 个写露营装备、互动真实的腰部小红书博主。代理商给的名单往往基于他们自己的资源。自己整理一份带粉丝数和报价的名单，一天就能有一个可以对照的基准。

## 路线一：接商单的博主，去蒲公英找

[小红书蒲公英达人搜索](/zh/apis/xiaohongshu/pgy/creators/search/)搜的是蒲公英，也就是品牌方下单合作小红书博主的达人广场，按笔记内容匹配。把领域词放进 `query`（露营装备），用 `followers_min`、`followers_max` 限定粉丝区间，`sort` 选 `most_followers` 或 `most_engagements`。每条结果已经带粉丝数、日常笔记的阅读和互动中位数、内容类目，以及图文和视频笔记报价（元）。翻 5 页，大约 100 个候选。

进了决选的，再用[小红书蒲公英达人详情](/zh/apis/xiaohongshu/pgy/creators/get/)补上获赞与收藏、内容和特色标签，以及每种笔记现在是否接单。

## 路线二：所有在写这个领域的人，从笔记里找

好博主未必都入驻了蒲公英。用[笔记搜索](/zh/apis/xiaohongshu/notes/search/)搜五个领域关键词（露营装备、帐篷 推荐、露营 新手），`sort=popular`，跨关键词给作者去重；在好几个关键词下都出现的，就是这个领域里大家默认会想到的人。搜索结果里没有粉丝数，要对每个作者调[博主信息](/zh/apis/xiaohongshu/users/get/)，拿粉丝数、获赞与收藏、笔记数和简介。想看近况，[博主笔记列表](/zh/apis/xiaohongshu/users/notes/list/)给出最新的 20 篇笔记。

蒲公英达人 ID 就是小红书用户 ID。两份名单按 ID 一合并，作者里谁接商单、谁不接，一眼就清楚。

## 费用

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 蒲公英 5 页，约 100 个带粉丝数和报价的达人 | 5 | $0.225 |
| 笔记搜索，5 个关键词 | 5 | $0.225 |
| 不在蒲公英名单里的 40 个作者，查主页 | 40 | $0.88 |
| 合计 | 50 | $1.33 |
| 可选：这 40 人的最新笔记 | 40 | $1.40 |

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

pgy = {c["id"]: c for c in get("/v1/xiaohongshu/search/pgy_creators", query="露营装备",
                                followers_min=10000, followers_max=200000, sort="most_engagements")["items"]}

authors = {}
for kw in ["露营装备", "帐篷 推荐", "露营 新手"]:
    for n in get("/v1/xiaohongshu/search/notes", query=kw, sort="popular")["items"]:
        authors[n["author"]["id"]] = n["author"]["name"]

for uid in [u for u in authors if u not in pgy][:40]:
    p = get("/v1/xiaohongshu/get/user", id=uid)["item"]
    print(p["name"], p["followers"], "未入驻蒲公英")
for c in pgy.values():
    print(c["name"], c["followers"], c["median_views"], [(r["name"], r["price"]) for r in c["rates"] or []])
```

## 这样拿不到的

- **粉丝画像和过往商单。** 上面两步不带，要另查：[蒲公英达人粉丝画像](/zh/apis/xiaohongshu/pgy/creators/audience/get/)给粉丝性别、年龄和地域的占比，每人 $0.045；[蒲公英达人笔记](/zh/apis/xiaohongshu/pgy/creators/notes/list/)可以只看合作笔记，能看到合作过的品牌，每页 $0.075。都只对入驻蒲公英的博主有效。
- **粉丝真假的判断。** 点赞或阅读相对粉丝数偏低是个信号，但算不上证据。
- **联系方式。** 通过蒲公英或博主主页上留的渠道联系。
- **成交价。** 蒲公英上的报价是刊例价，服务费和折扣在下单时结算。

## 其他选择

蒲公英后台可以按类目、报价、粉丝画像筛选，真要下单时应该用它。代理商的价值在于谈判和关系。会员制数据平台不写代码也能按类目看博主榜单。想把小红书和抖音放在一起按粉丝区间和预算过滤，见[按粉丝区间和报价筛选达人](/zh/answers/creator-shortlist-followers-price/)。更完整的流程见[找博主](/zh/solutions/creator-discovery/)。

## 用到的接口

- [小红书蒲公英达人搜索](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/search/) `xiaohongshu.pgy.creators.search`：$0.045/次 · 每页约 20 位达人
- [小红书蒲公英达人详情](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/get/) `xiaohongshu.pgy.creators.get`：$0.045/次
- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`：$0.022/次
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记
- [小红书蒲公英达人粉丝画像](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/audience/get/) `xiaohongshu.pgy.creators.audience.get`：$0.045/次
- [小红书蒲公英达人笔记](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/notes/list/) `xiaohongshu.pgy.creators.notes.list`：$0.075/次 · 每页约 8 篇笔记

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [小红书蒲公英的达人数据和报价有 API 吗？](https://okdata.online/zh/answers/xiaohongshu-pgy-creator-data-api/)
- [怎么用 API 查小红书博主的粉丝数、获赞与收藏和笔记数？](https://okdata.online/zh/answers/xiaohongshu-creator-profile-followers/)
- [能让 AI 智能体帮我筛选小红书、抖音的达人吗？](https://okdata.online/zh/answers/ai-agent-creator-shortlist/)
- [有没有能拿达人数据和报价的 API？星图、蒲公英、花火怎么一起查](https://okdata.online/zh/answers/chinese-kol-data-rates-api/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/xpzouying/xiaohongshu-mcp/pull/729
- https://github.com/xpzouying/xiaohongshu-mcp/issues/396

更新于 2026-12-15
