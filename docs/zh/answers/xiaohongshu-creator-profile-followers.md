网页版：https://okdata.online/zh/answers/xiaohongshu-creator-profile-followers/

# 怎么用 API 查小红书博主的粉丝数、获赞与收藏和笔记数？

> 用主页链接或用户 ID 查询任意小红书博主的粉丝数、获赞与收藏、笔记数、简介和认证信息，按博主计费。

**简短回答：**把博主主页链接、xhslink.com 分享短链或用户 ID 传给 okdata 的小红书博主信息接口即可。每查一个 $0.022，返回粉丝数、关注数、获赞与收藏、笔记数、简介和认证；查 50 个博主共 $1.10。

代理商发来 50 个小红书博主的候选名单，全是链接，周五开会前要整理成一张有粉丝数和互动数据的表。一个个点开主页手抄数字，一下午就没了。爬虫的博主模式偏偏最容易在这一步出问题，页面一改版就是主页为空或者解析报错。每个博主直接用链接调一次博主信息接口，这些数字就都有了。

## 一个博主一次调用

[小红书博主信息](/zh/apis/xiaohongshu/users/get/)接口接受 `url`（`xiaohongshu.com/user/profile/...` 主页链接，或从 App 复制的 xhslink.com 分享短链）或 `id`（24 位用户 ID）。返回：

- `followers` 粉丝数、`following` 关注数
- `likes`：小红书把获赞和收藏合成一个数展示，这里就是这个数
- `posts`：发布的笔记数
- `name` 昵称、`username`（主页上显示的小红书号）、`bio` 简介、`verified` 认证、`avatar_url` 头像
- 加 `view=full` 时，主页展示的 IP 属地在 `ext` 里

## 费用

| 博主数 | 调用次数 | 费用 |
|---|---|---|
| 1 | 1 | $0.022 |
| 50 | 50 | $1.10 |
| 500 | 500 | $11.00 |

想顺便看看近期表现，可以再取一页[博主笔记列表](/zh/apis/xiaohongshu/users/notes/list/)，约 20 篇，带点赞、收藏、评论数。50 个博主各查主页加一页笔记，共 $2.85。

## 调用示例

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/get/user" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.xiaohongshu.com/user/profile/5f1234567890abcdef123456' \
  --data-urlencode 'fields=id,name,followers,likes,posts,verified'
```

`fields` 只保留表格里要用的列。

## 粉丝增长怎么看

主页只展示当天的数字。入驻了蒲公英的博主，可以用[蒲公英粉丝趋势](/zh/apis/xiaohongshu/pgy/creators/followers/history/)取最近 30 天或 60 天每天的粉丝数，每位 $0.045。其他博主就定期查一次，一般每周一次足够，把结果连同 `meta.fetched_at` 时间存下来。10 个博主每周查一次，一年 520 次，共 $11.44。

## 限制

- 只能查公开主页。私密或被封的账号返回 `not_found`，这次调用照常计费。
- 主页里没有粉丝画像、报价和投放数据。报价和粉丝画像在小红书蒲公英平台上；入驻了蒲公英的博主，可以用[蒲公英达人详情](/zh/apis/xiaohongshu/pgy/creators/get/)和[蒲公英粉丝画像](/zh/apis/xiaohongshu/pgy/creators/audience/get/)读，分别 $0.045 和 $0.045。
- 搜索结果和评论里都不带粉丝数，粉丝数要从这个接口查。

## 其他做法

只看几个博主，直接在 App 里看主页更快。如果你通过蒲公英下单，想批量读报价和粉丝画像，见[小红书蒲公英的达人数据和报价有 API 吗](/zh/answers/xiaohongshu-pgy-creator-data-api/)。要批量处理公开数据，可以看[达人发现方案](/zh/solutions/creator-discovery/)，从一个关键词一路做到博主排名表。

## 用到的接口

- [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`：$0.022/次
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记
- [小红书蒲公英达人粉丝趋势](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/followers/history/) `xiaohongshu.pgy.creators.followers.history`：$0.045/次
- [小红书蒲公英达人详情](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/get/) `xiaohongshu.pgy.creators.get`：$0.045/次
- [小红书蒲公英达人粉丝画像](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/audience/get/) `xiaohongshu.pgy.creators.audience.get`：$0.045/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [怎么找某个领域的小红书博主，并拿到他们的粉丝数？](https://okdata.online/zh/answers/xiaohongshu-find-kol-creators/)
- [小红书蒲公英的达人数据和报价有 API 吗？](https://okdata.online/zh/answers/xiaohongshu-pgy-creator-data-api/)
- [有没有能拿达人数据和报价的 API？星图、蒲公英、花火怎么一起查](https://okdata.online/zh/answers/chinese-kol-data-rates-api/)
- [能让 AI 智能体帮我筛选小红书、抖音的达人吗？](https://okdata.online/zh/answers/ai-agent-creator-shortlist/)
- [怎么用 AI 每天自动生成竞品在小红书、抖音的发布日报？](https://okdata.online/zh/answers/ai-competitor-daily-report/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/xpzouying/xiaohongshu-mcp/issues/206
- https://github.com/xpzouying/xiaohongshu-mcp/issues/871

更新于 2026-12-12
