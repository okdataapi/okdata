网页版：https://okdata.online/zh/answers/xiaohongshu-brand-complaints/

# 怎么在小红书上找到用户对某个品牌的吐槽和差评？

> 找出小红书上关于某个品牌或产品的负面笔记和评论：用户真正会用的搜索词、评论怎么拉，以及一份报告的成本。

**简短回答：**用品牌名加上小红书用户描述糟糕体验的词（避雷、踩雷、翻车、拔草）按最新排序去搜，再把讨论最多的几篇笔记的评论拉下来筛一遍。用 okdata 做一份周报，搜索 10 页加评论 30 页，共 $2.25。

小红书上的差评很少直接写“投诉”两个字。它可能是一篇标题叫“避雷！这款面霜千万别买”的笔记，下面 300 条评论都在附和；也可能是一篇语气平和的测评，真正的问题藏在评论区里。品牌团队如果只搜品牌名，看到的多半是广告和粉丝帖。窍门在于，按不满意的用户会怎么写去搜。

## 第一步：带上吐槽词去搜

用[小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)，品牌名或产品名加上避雷、踩雷、翻车、拔草、难用、过敏、售后这类词。做日常监测用 `sort=latest`，想找杀伤力最大的笔记用 `sort=popular`。

## 第二步：重点笔记读评论

评论数最高的几篇，调[笔记评论](/zh/apis/xiaohongshu/notes/comments/list/)。每条评论带内容、点赞数、回复数和 IP 属地；按点赞排序，就能看出哪些吐槽得到了最多人认同。

## 第三步：筛选

用一组关键词（退款、假货、坏了、烂脸、客服）过滤能抓住大部分。再让大模型把评论按主题归类，补上剩下的。每条摘录旁边留着笔记链接，方便有人去回复。

## 每周一份报告的费用

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 5 种吐槽说法 × 2 页 | 10 | $0.45 |
| 前 10 篇笔记 × 3 页评论 | 30 | $1.80 |
| 每周合计 | 40 | $2.25 |

## 示例

```bash
for w in 避雷 踩雷 翻车 售后; do
  curl -s -G "https://api.okdata.online/v1/xiaohongshu/search/notes" \
    -H "Authorization: Bearer $OKDATA_API_KEY" \
    --data-urlencode "query=某品牌 $w" -d sort=latest \
    -d fields=id,title,url,metrics.comments,published_at
done
```

## 限制

- 只有一级评论。每条带回复数，吵得厉害的地方就是回复数特别多的那几条。
- 搜索是模糊匹配，上报之前先人工看一眼。
- 只有公开内容。私密群聊和私信里的抱怨，外人谁也看不到。
- 每页单独扣费，给每种说法设个翻页上限。

## 其他选择

舆情系统用看板和预警做同样的事，适合不想写脚本的团队。MediaCrawler 也能用登录账号抓到同样的笔记和评论。连同抖音、微博在内的完整做法，见[口碑监测方案](/zh/solutions/word-of-mouth/)。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`：$0.06/次 · 每页约 10 条评论
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [怎么批量获取小红书笔记数据？](https://okdata.online/zh/answers/xiaohongshu-batch-notes-data/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [有没有不用扫码登录的小红书 MCP？](https://okdata.online/zh/answers/xiaohongshu-mcp-qr-login-expires/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/huihuidawang231222-del/social-media/issues/2
- https://github.com/xpzouying/xiaohongshu-mcp/issues/214

更新于 2026-11-12
