网页版：https://okdata.online/zh/answers/xiaohongshu-saves-vs-likes-purchase-intent/

# 小红书笔记看点赞还是看收藏？哪个更能看出用户想买

> 点赞是情绪，收藏是准备照着做。按收藏/点赞给笔记排序，选品、挑达人、定内容方向都更准，附一次实跑：取暖类热门 74 篇笔记。

**简短回答：**看收藏。点赞是看着开心，收藏是打算回头照着做、照着买，所以选品和找内容方向应该按收藏/点赞排，而不是只按点赞排。2026 年 12 月拉了小红书「电热毯」「取暖器」热门 74 篇笔记，收藏/点赞中位数 0.47，收藏比点赞多的只有 1 篇：用养猪场保温灯当取暖器。用okdata按关键词搜笔记，每篇都带赞、藏、评、转，一页约 20 篇 $0.045。

做选品或者找竞品内容，很多人第一步是把小红书笔记按点赞排。这样看到的是大家爱看什么，不一定是大家想买什么、想照着做什么。

收藏更接近后者。点赞是一个反应，收藏是把笔记存进自己的收藏夹，准备之后再翻出来，攻略、清单、对比、土办法最容易被收藏。

## 一次实跑

2026 年 12 月 4 日上午，用开源脚本 [xiaohongshu-keyword-monitor](https://github.com/okdataapi/xiaohongshu-keyword-monitor) 按「热门」拉了「电热毯」「取暖器」两个词各 2 页，4 次调用 80 行，去重 74 篇。

| 笔记 | 点赞 | 收藏 | 收藏/点赞 |
|---|---|---|---|
| 山姆假壁炉实拍 | 8,797 | 1,671 | 0.19 |
| 天冷了，爷爷拿出了十年前的电热毯 | 7,845 | 352 | 0.04 |
| 养猪场灯做取暖器比小太阳舒服很多 | 6,612 | 7,446 | 1.13 |

点赞最高的两篇，一篇是好看的商品图，一篇是家里的小故事，大家点个赞就走了。养猪场灯那篇是能照着做的便宜办法，74 篇里只有它收藏比点赞多，分享也有 3,430 次。74 篇的收藏/点赞中位数是 0.47。

评论数要单独看。一篇「0元抱走」的取暖器体验官招募，404 赞、668 条评论，因为参加抽奖要评论。抽奖帖的评论数说明不了兴趣。

## 收藏/点赞怎么用

- **选品**：按品类关键词搜，再按收藏/点赞排，排在前面的笔记说明大家在收藏什么问题、什么解决办法。
- **挑达人**：比较达人自己笔记的收藏/点赞，而不只是赞。笔记常被收藏的达人，更能带动行动。
- **定内容方向**：收藏/点赞高的多是攻略、对比和教程，照这个形式写 brief。

[关键词搜笔记](/zh/apis/xiaohongshu/notes/search/)返回的每篇笔记都带 `metrics.likes`、`metrics.favorites`（收藏）、`metrics.comments`、`metrics.shares`，一页约 20 篇 $0.045；像上面两个词各 2 页，是 $0.18。要跟踪某一篇的变化，用[笔记详情](/zh/apis/xiaohongshu/notes/get/)按 ID 读（$0.045）；要看一个达人的全部笔记，用[用户笔记列表](/zh/apis/xiaohongshu/users/notes/list/)。

脚本每次运行都把数据追加进 CSV，每天跑一次就能看出哪些笔记的收藏还在涨。不用小红书账号和 Cookie，新 key 自带 $0.20 试用额度。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [怎么批量获取小红书笔记里的全部原图？](https://okdata.online/zh/answers/xiaohongshu-note-images-api/)
- [怎么区分小红书的视频笔记和图文笔记？](https://okdata.online/zh/answers/xiaohongshu-note-type-video-image/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-04）：

- https://github.com/okdataapi/xiaohongshu-keyword-monitor

更新于 2026-12-04
