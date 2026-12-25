网页版：https://okdata.online/zh/answers/xiaohongshu-hot-topics-api/

# 有没有获取小红书热点话题的 API？

> 通过 API 获取小红书当前推荐给创作者的热点话题和热度，以及它和 App 搜索框里的热搜榜有什么区别。

**简短回答：**有。okdata 的小红书热点话题接口返回小红书当前推荐给创作者的话题，每个带热度，一次约 20 条，$0.035；每天存一次，一个月共 $1.05。它是创作灵感榜，不是 App 搜索里的热搜，想知道大家实际在发什么，要配合笔记搜索一起用。

内容团队每周一排下周的小红书选题，希望从平台正在推的方向出发，而不是凭感觉。创作中心里能看到推荐的热点话题，但没法导出，每周往选题文档里手抄一遍很烦。热点话题接口能把这份列表以数据形式给你，直接放进选题文档。

## 接口返回什么

[小红书热点话题](/zh/apis/xiaohongshu/trends/list/)返回小红书当前推荐给创作者的热点话题。每一行有 `rank` 排名、`name` 话题名、`heat` 热度，以及一个 `url`，打开就是这个话题在小红书上的搜索结果。一次返回约 20 个话题，列表还有后续时，顺着 `page.next_cursor` 继续取。

要先说清楚它是什么：这是创作灵感流，也就是小红书希望创作者去写的话题。它不是 App 搜索框里的“热搜”，也不是热门笔记列表。

## 从话题到笔记

想知道一个话题的实际热度，就去搜它：

1. 取热点话题。
2. 挑出和品牌相关的几个，用[笔记搜索](/zh/apis/xiaohongshu/notes/search/)，`sort=popular` 看已经跑出来的笔记，`sort=latest` 看现在有多挤。

| 每周选题 | 调用次数 | 费用 |
|---|---|---|
| 热点话题 1 页 | 1 | $0.035 |
| 选出 5 个话题，各搜 1 页 | 5 | $0.225 |
| 每周合计 | 6 | $0.26 |

## 示例

```bash
curl -s "https://api.okdata.online/v1/xiaohongshu/list/trends" \
  -H "Authorization: Bearer $OKDATA_API_KEY" | jq -r '.data.items[] | "\(.rank)\t\(.heat)\t\(.name)"'
```

## 历史数据和限制

- 没有历史数据接口。想看话题的起落，就每天存一份快照，连同 `meta.fetched_at` 时间一起存。每天一次存 30 天，共 $1.05。
- 列表反映的是调用那一刻小红书展示的内容，一天之内会变。
- 热度是小红书自己的数字，只在同一份列表里有可比性。

## 其他选择

App 里的创作中心免费，一个人每周看一次完全够用。如果要跨平台排选题，抖音和微博的热搜也能取，比如[抖音热搜榜](/zh/apis/douyin/trends/list/)。完整的选题流程可以看[趋势研究方案](/zh/solutions/trend-research/)。

## 用到的接口

- [小红书热点话题](https://okdata.online/zh/apis/xiaohongshu/trends/list/) `xiaohongshu.trends.list`：$0.035/次 · 每页约 20 条榜单
- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [人在海外，怎么让 AI 读到国内版小红书的数据？](https://okdata.online/zh/answers/xiaohongshu-data-for-agents-outside-china/)
- [怎么搭一个小红书爆款笔记库，用来找选题、拆爆文？](https://okdata.online/zh/answers/xiaohongshu-viral-notes-library/)
- [人在海外，怎么按行业拿到小红书的热点话题和热门笔记数据？](https://okdata.online/zh/answers/xiaohongshu-trending-topics-by-category/)
- [view=compact 和 fields= 是做什么的，会影响价格吗？](https://okdata.online/zh/answers/api-view-fields-params/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/newsnext/newsnow/issues/19
- https://github.com/fxbin/TopicEye/issues/215

更新于 2026-11-12
