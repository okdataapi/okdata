网页版：https://okdata.online/zh/answers/choose-chinese-social-media-data-api/

# 人在海外，怎么挑一个拿小红书、抖音、微信数据的 API？

> 写给海外的品牌、出海营销机构、研究机构和给 AI 接中国数据的开发者：选小红书、抖音、微信数据源之前要看的六件事，和一个下午就能做完的试跑。

**简短回答：**看六件事：覆盖哪些中国平台和哪类数据；人在海外、没有国内手机号和账号能不能用；数据新不新；字段和文档有没有英文；AI 智能体能不能直接调；付款方式合不合适。然后拿自己的真实任务试跑一个下午再定。作为参照，在 okdata 上搜一次小红书笔记 $0.045，搜一次抖音视频 $0.022。

欧洲的护肤品牌上新前想知道中国消费者在小红书、抖音上怎么评价这个品类；新加坡的营销机构要每周看客户竞品公众号的动向；研究团队要一批微博语料；AI 团队想让智能体回答关于中国消费者的问题。他们第一步要的都一样：人在海外，稳定地拿到中国社媒数据。下面这几个问题能分出哪个数据源用得下去、哪个用不下去。

## 1. 覆盖的平台和数据，是不是你真正要的？

中国的消费讨论分散在比海外更多的 App 里，每个平台的数据类型也不同：

- **小红书**：种草笔记、测评和教程，带赞、藏、评。收藏很关键，用户会把打算买的东西收藏起来。
- **抖音**：短视频、评论、热搜、直播间，以及官方达人平台星图上的达人报价。
- **微信**：公众号文章（品牌和媒体首发的地方）、视频号、微信搜一搜。
- **微博、B 站、快手、知乎**：新闻和舆论、长视频、下沉市场、问答。
- **电商**：淘宝天猫、1688、闲鱼、抖音电商的商品和评价。

先把你的任务拆成五六个具体调用（比如「按关键词搜小红书笔记，再读前 20 篇的评论」），逐个核对有没有，别只看首页上的平台图标。okdata 上对应的是 [小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)、[抖音视频搜索](/zh/apis/douyin/videos/search/)、[公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/)、[星图达人搜索](/zh/apis/douyin/xingtu/creators/search/) 等，143 个平台共 1401 个接口。

## 2. 人在海外、没有国内账号，能不能用？

海外团队自己动手，大多卡在这里：

- 2026 年 11 月起，海外 IP 打开 xiaohongshu.com 的笔记和主页会被跳到 rednote.com（[#906](https://github.com/xpzouying/xiaohongshu-mcp/pull/906)）。
- 用海外手机号注册的是 RedNote 账号，需要登录 xiaohongshu.com 的工具用不了它（[#609](https://github.com/xpzouying/xiaohongshu-mcp/issues/609)）。
- 官方开放平台（[抖音](https://developer.open-douyin.com/)、小红书、微信）服务的是用自己账号经营的商家和合作方，不提供搜索公开内容。

所以要问：这个数据源要不要你的登录、Cookie、国内手机号或国内 IP？一个 Key、在哪台服务器上都能调的数据源，这四样都不需要，你自己的账号也完全不参与。

## 3. 数据新不新？

有的数据源返回的是几周前采集入库的数据，有的是你调用时现读公开页面。做趋势和上新，新鲜度决定结果有没有用。看每次返回里有没有标明数据是什么时候读到的（okdata 是 `meta.fetched_at`），再拿当天发布的内容试一下。

## 4. 字段和文档有没有英文？

不同平台对同一件事叫法不同：点赞、赞、收藏、分享、转发。统一成一套英文字段的数据源，能省掉一层转换；有英文文档，海外工程师能省一周。内容本身保持中文正好，交给大模型翻译和总结。

## 5. AI 智能体能不能直接调？

数据要给 AI 助手或智能体用，就看有没有托管的 MCP（Claude、Cursor 和大多数智能体框架填一个地址就能接）、工具说明清不清楚、能不能给每个 Key 设花费上限。没有这些就得自己写胶水代码并一直维护。okdata 的接入说明在 [/zh/mcp/](/zh/mcp/)。

## 6. 付款方式合不合适？

海外团队要的是国际信用卡或对公转账、美元计价、能开发票、没有最低合同。另外看能不能从小额开始：只卖年费的数据源，试用一周的成本就很高。

## 一个下午的试跑

1. 挑两三个你真会跑的任务，关键词用中文（「护肤」比「skincare」搜出来的多得多）。
2. 在每个候选数据源上跑一遍，按任务记下：拿到多少条能用的、多少字段是空的、最新一条有多新、花了多久、花了多少钱。
3. 用花费除以能用的条数，比较每 1000 条能用数据的成本，而不是比价目表。
4. 第二天把其中一个任务再跑一遍。只能跑通一次的数据源，上线后一样会掉链子。

## 所有数据源都一样的限制

- 只能拿公开数据。私信、平台不公开的粉丝列表和需要登录才能看的内容都拿不到，也不应该拿。
- 小红书不公开浏览量，排序看赞、藏、评。
- 数据用来研究产品、内容和市场，不要用来给个人建档。

想看这六条放到真实任务里是什么样，可以看 [人在海外怎么让 AI 读到小红书](/zh/answers/xiaohongshu-data-for-agents-outside-china/) 和 [抖音、小红书达人报价：11 个品类的刊例价](/zh/answers/douyin-xiaohongshu-influencer-rates-2026/)，两页都有调用、花费和结果。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章
- [抖音星图达人搜索](https://okdata.online/zh/apis/douyin/xingtu/creators/search/) `douyin.xingtu.creators.search`：$0.005/次 · 每页约 20 位达人

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)

## 资料来源

- [xiaohongshu-mcp #906：海外 IP 访问 xiaohongshu.com 会被跳到 rednote.com](https://github.com/xpzouying/xiaohongshu-mcp/pull/906) (读取于 2026-11-12)
- [xiaohongshu-mcp #609：海外手机号注册的是 RedNote 账号](https://github.com/xpzouying/xiaohongshu-mcp/issues/609) (读取于 2026-11-12)
- [抖音开放平台（官方）](https://developer.open-douyin.com/) (读取于 2026-11-12)

更新于 2026-11-21
