网页版：https://okdata.online/zh/answers/data-api-balance-expire/

# 数据接口充的余额不用完会过期吗？

> 社媒数据接口的预充值余额会不会过期，充值前该问清楚哪几件事，以及一笔小额余额够微博、小红书任务用多久。

**简短回答：**在 okdata 上不会过期：充进去的钱一直留在账户里，直到你用掉为止，没有按月清零。这对不常用的任务很合适，比如每季度查 200 次小红书（$9.00），或者一整年每小时存一次微博热搜（$21.90）。不少接口的额度是会过期的，在哪儿充值都先问清楚。

担心这个很正常。V2EX 上就有人发现 [AI 接口的余额还没用就过期了](https://www.v2ex.com/t/1099592)，按套餐卖的数据工具也大多是每月额度清零。对一年只买几次社媒数据的团队来说，过期规则有时比单价还要紧。

## 这里是怎么算的

- 余额以美元计，不用完就一直在。没有套餐、没有月费，也不清零。
- 每次调用从余额里扣这次的价格。请求到了平台的调用，返回为空、查不到或出错也照常计费；参数错误这类还没请求平台就被拦下的不扣。
- 新 key 自带 $0.20，先试着用。

## 一笔小余额能用多久

| 任务 | 接口 | 次数 | 费用 |
|---|---|---|---|
| 每季度品牌巡检，搜 200 次 | [小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/) | 200 | $9.00 |
| 同样的巡检做满四个季度 | 小红书笔记搜索 | 800 | $36.00 |
| 一整年每小时存一次微博热搜 | [微博热搜](/zh/apis/weibo/trends/list/) | 8760 | $21.90 |

既然不会过期，为一年的零散任务一次充够也没问题，不用赶在某个日期前花完。

## 随时看剩多少

```bash
# 余额，以及当前 key 的频率限制
curl -s "https://api.okdata.online/v1/account" -H "Authorization: Bearer $OKDATA_API_KEY"

# 每次调用也会返回扣费后的余额
curl -s "https://api.okdata.online/v1/weibo/list/trends" -H "Authorization: Bearer $OKDATA_API_KEY" \
  | jq '.meta.billing'
```

## 在任何一家充值前，问这四件事

1. 付费充值的余额会不会过期，多久过期？
2. 赠送或活动额度是不是单独计算、过期更早，扣费时是不是先扣它？
3. 每月套餐里没用完的额度能不能结转，还是直接清零？
4. 没用完的余额能不能退，怎么退？

按 okdata 的[服务条款](/zh/terms/)，充值一经完成不予退款：未用完的余额不退，这也是余额永不过期的另一面。如果打算一次充比较大的金额、想先问清楚，可以发邮件给 hello@okdata.online。价格和哪些情况不收费，都在[价格页](/zh/pricing/)。

## 用到的接口

- [微博热搜](https://okdata.online/zh/apis/weibo/trends/list/) `weibo.trends.list`：$0.0025/次 · 每页约 50 条榜单
- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记

## 更多微博内容

- [微博 API](https://okdata.online/zh/apis/weibo/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [能不能给 ChatGPT 接上抖音、小红书的数据？](https://okdata.online/zh/answers/chatgpt-douyin-xiaohongshu-data/)
- [做一个社媒舆情监测，每个月大概要花多少钱？](https://okdata.online/zh/answers/social-listening-monthly-budget/)
- [view=compact 和 fields= 是做什么的，会影响价格吗？](https://okdata.online/zh/answers/api-view-fields-params/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [怎么做一个每天早上把微博、抖音、B站、小红书热榜用 AI 总结后推到群里的机器人？](https://okdata.online/zh/answers/ai-hot-search-digest-bot/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://www.v2ex.com/t/1099592
- https://www.v2ex.com/t/929295

更新于 2026-11-12
