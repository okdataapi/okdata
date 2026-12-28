网页版：https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/

# 让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）

> 给 Claude、Cursor、豆包工作、WorkBuddy 接小红书、抖音、公众号数据：开源自部署 MCP、Agent 工具包和浏览器自动化、托管数据 MCP 对比，能读什么、要不要登录、怎么收费、哪些客户端能接。

填一个 key 就能让 AI 读小红书、抖音和公众号公开数据的，是托管数据 MCP，比如 okdata：地址 https://api.okdata.online/mcp，find 和 describe 免费，call 按接口计费，小红书笔记搜索每页 $0.045，抖音视频评论每页 $0.0025，公众号文章详情每篇 $0.022；请求到了平台的空结果和出错也照常计费，只读。另外两类是自己部署的开源 MCP（小红书方向的要扫码登录你的账号，还能发笔记；抖音方向的多按链接读，不能搜索）和浏览器自动化 MCP。公众号目前没有还在维护的开源读取方案。以上核对于 2026-11-12。

更新于 2026-12-11 · 其他方案核对于 2026-11-12

Claude、Cursor、豆包工作、WorkBuddy 自己都打不开小红书笔记、抖音视频和公众号文章，要靠 MCP 服务器给它们接上工具。能用的方案分三类：在自己电脑上跑、用自己账号或访客身份去抓的开源 MCP；给 Agent 装的工具包和浏览器自动化；以及填一个 key 就能连的托管数据 MCP。下面先说 okdata 的 MCP 能做什么，再按 3 类方案比，最后讲各客户端怎么接。

## okdata 的 MCP：一个地址，三个平台

okdata 是托管数据 MCP，地址 `https://api.okdata.online/mcp`，请求头里放 key 就能连，不需要小红书、抖音或微信账号。它有六个工具：

- `find` 和 `describe`：按需求找接口、看参数和价格，免费，不需要 key。Agent 可以先查清楚再决定调不调。
- `call`：调用接口，按接口价格收费，$0.00033 起。比如[小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/)每页 $0.045，[小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/)每页 $0.06，[抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/)每页 $0.022，[抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/)每页 $0.0025，[公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/)每页 $0.028，[公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/)每篇 $0.022。
- `collect_items`：替你连续翻一个列表接口，最多 1000 条，每页按接口价格收费，结果给 CSV 和 JSON lines 下载链接。
- `read_more` 读被截断的长结果，`account` 查余额，都免费。

一共 146 个平台、1408 个接口，含抖音、小红书、公众号和视频号。请求到了平台的调用，返回为空、查不到或出错也照常计费；参数错误这类还没请求平台就被拦下的不扣费。注册送 $0.20，最低充 15 美元，可刷卡、支付宝、微信支付。

## 先看对比表

开源方案和托管服务各家不同，表里写的是这一类的常见情况，我们 2026-11-12 核对过；客户端的支持情况来自各自的官方文档。

| 方案 | 能读什么 | 怎么收费 | 登录 / Cookie | 风险和维护 | 适合谁 |
|---|---|---|---|---|---|
| okdata（托管数据 MCP） | 146 个平台、1408 个接口，含抖音、小红书、公众号和视频号 | 按次，`find`、`describe` 免费，`call` $0.00033 起；送 $0.20 | 不需要平台账号，一个 key | 只读，不能发帖评论；请求到了平台的空结果和出错也计费 | 要在 Agent 里读三个平台公开数据、不想管登录的人 |
| 其他托管数据 MCP | 多个平台的公开数据，覆盖和工具数各家不同 | 按次；有的公开价格，有的登录后才能看 | 服务商的 key 或 OAuth | 失败、空结果扣不扣费各家规则不同 | 要多平台、按次付费的人 |
| 开源 MCP：小红书方向（自部署） | 搜索、笔记详情、评论、博主主页、首页推荐；有的还能发笔记、评论、点赞、收藏 | 免费，自己出机器 | 扫码登录自己的小红书账号；有的要求同一账号不能同时在别的网页端登录 | 后果算在登录的账号上 | 想让 Agent 替自己运营小红书账号的人 |
| 开源 MCP：抖音方向（自部署） | 按链接或账号读作品、作者、评论和回复，无水印下载，转文字；有的只做链接解析和文案提取 | 免费，自己出机器；转文字有时要付费的语音识别服务 | 有的用无头浏览器生成访客身份，不用 Cookie；访客拿不到抖音搜索结果和话题作品 | 要自己跑 Docker；导入登录 Cookie 能看更多，但不排除封号；有的项目已归档 | 能自己部署、主要按链接读抖音的人 |
| Agent 工具包 | 装进 Claude Code、Codex 这类命令行 Agent，小红书能搜笔记、读正文、看评论 | 免费 | 小红书要登录，复制你 Chrome 里的登录到专用浏览器 | 不是 MCP 服务器；渠道会随反爬情况增减 | 用命令行 Agent、只需要小红书的人 |
| 浏览器自动化 MCP | 浏览器里能打开的任何页面 | 免费 | 用你浏览器里的登录 | 每一步都要读页面，很占上下文；账号风险同上 | 偶尔看几个页面 |

## 自己部署的开源 MCP

### 小红书方向

小红书的开源 MCP 一般在本机起一个 HTTP 服务，地址形如 `http://localhost:端口/mcp`。常见的工具有搜笔记、读笔记和评论（有的默认只返回前几条一级评论，可以展开回复）、看博主主页、看首页推荐，有的还能发图文和视频笔记、评论、回复、点赞、收藏。

代价是要用自己的小红书账号扫码登录，有的项目写明同一个账号不能同时在多个网页端登录，并建议先完成实名认证。它最适合让 Agent 以你的身份运营账号；只想读别人的公开笔记，就要掂量账号风险值不值。小红书用户服务协议禁止以“非法抓取、模拟下载”等方式盗取平台上的视频、图文和用户信息。登录过期的处理见[小红书 MCP 扫码登录老是过期](https://okdata.online/zh/answers/xiaohongshu-mcp-qr-login-expires/)。

### 抖音方向

抖音方向的开源项目大致两种。一种是自托管的数据服务，用 Docker 跑起来后有 REST API 和 MCP，能读作品、作者、评论和评论回复，下载无水印视频，还能在本机转文字。为了不让你复制 Cookie，有的项目用无头浏览器生成访客身份；代价是抖音对访客不给搜索结果和话题下的作品，所以这两项没有。自己导入登录 Cookie 能看到更多，但不排除封号。

另一种只做链接处理：把抖音、小红书等平台的分享链接转成元数据、正文和带时间的字幕，转文字可能要用付费的语音识别服务，评论一般只给不翻页的一小份样本。这类项目里有的已经归档、不再更新，用之前先看仓库状态。

### 公众号：开源读取方案基本断档

截至 2026-11-12，我们没找到还在维护、有一定使用量的公众号读取 MCP：我们查到的开源导出工具里，有的在 2026 年 7 月停止维护（README 写的原因是微信关闭了上游核心接口），靠微信读书账号读公众号的 RSS 工具已归档，Agent 工具包也在 2026 年 6 月去掉了微信渠道。star 最多的公众号 MCP 管理的是你自己的号：草稿、素材、发布，要填自己号的 AppID 和 AppSecret，读不了别人的文章。

要读别人的公众号，现在基本只能用托管接口，见[公众号文章数据接口对比](https://okdata.online/zh/compare/wechat-article-data-apis/)。

## Agent 工具包和浏览器自动化

Agent 工具包不是 MCP 服务器，而是装进 Claude Code、Codex 这类命令行 Agent 的一组工具，让 Agent 自己按说明安装。小红书一般是可选渠道：搜笔记、读正文、看评论；第一次使用会把你 Chrome 里的小红书登录复制到它的专用浏览器，所以最好换成小号。有的工具包已经因为读取越来越容易被反爬拦下，去掉了部分平台的渠道。

浏览器自动化 MCP 什么网页都能操作，前提是浏览器里登录了对应账号。它每一步都要把页面结构交给模型，读几十篇笔记就会很占上下文。

## 托管数据 MCP：填一个 key 就能用

托管 MCP 跑在服务商那边，客户端连一个远程地址，请求头里放 key。好处是不用管登录和签名，三个平台一起覆盖；代价是按次付费，而且只能读公开数据。okdata 就属于这一类，见上文。比较同类服务时看三件事：

- **价格是不是公开**：有的写在官网上，有的要登录后台才能看到。
- **哪些情况扣费**：失败、超时、空结果扣不扣。
- **怎么接**：一个地址覆盖全部平台，还是每个平台单独一个地址；Agent 能不能在花钱前先查到接口和价格。

## okdata 不做什么

- 不能发笔记、评论、点赞或私信，只读公开数据。
- 读不到只有登录后才看得到的内容，比如小红书首页推荐流。
- 没有账号后台数据，比如你自己笔记的浏览量和粉丝来源。

## 各客户端怎么接

| 客户端 | 在哪里加 | 本机部署的开源 MCP | 托管地址加请求头 |
|---|---|---|---|
| Claude Code | `claude mcp add --transport http 名称 地址 --header "Authorization: Bearer …"` | 能 | 能 |
| Claude 桌面版和网页版 | 设置里的自定义连接器，免费版只能加 1 个 | 不能当连接器加：连接器从 Anthropic 云端发起连接，访问不到你电脑上的 localhost | 能：登录授权（OAuth），或在开放了请求头的账号里填请求头 |
| Cursor | `mcp.json`，远程服务器写 `url` 和 `headers` | 能，支持 stdio、SSE、Streamable HTTP | 能 |
| 豆包工作 | 插件 → 新建自定义连接器，传输类型可选 HTTP 或 STDIO，可加自定义 Headers | 能 | 能 |
| WorkBuddy | 连接器管理 → 自定义连接器，安装自定义 MCP 服务，写法和 MCP 配置一样 | 能，官方 MCP 指南演示的就是本地服务 | WorkBuddy 文档没单独演示；同团队 CodeBuddy 的 MCP 文档支持 `http` 类型加 `url`、`headers` |

普通豆包聊天（App 和网页）里，我们没找到让用户自己添加 MCP 的入口，目前能加的是豆包工作。okdata 在各客户端里的具体写法见 [Claude Code](https://okdata.online/zh/integrations/claude-code/)、[Cursor](https://okdata.online/zh/integrations/cursor/)、[豆包](https://okdata.online/zh/integrations/doubao/)和 [WorkBuddy](https://okdata.online/zh/integrations/workbuddy/) 的接入页。

## 怎么试

注册拿到 key 后，在 Claude Code 里加上 okdata：

```bash
claude mcp add --transport http --scope user okdata https://api.okdata.online/mcp \
  --header 'Authorization: Bearer ${OKDATA_API_KEY}'
```

然后直接说“搜一下小红书上关于露营装备的笔记，挑评论最多的三篇读评论”。Agent 会先用 `find` 找接口、看价格，再用 `call` 调用。其他客户端的写法见 [MCP 页面](https://okdata.online/zh/mcp/)。

## 怎么选

- **要让 Agent 替你发小红书、回评论**：小红书方向的开源 MCP。托管数据 MCP 都只读。
- **只按链接读抖音视频、评论或转文字，能自己跑 Docker**：抖音方向的开源数据服务。要搜索抖音，访客身份做不到。
- **只要把抖音、小红书的视频转成文案**：做链接解析和转写的开源工具。
- **要读别人的公众号**：只能用托管数据 MCP，开源方案目前断档。
- **三个平台都要读，又不想维护登录**：托管数据 MCP，比如 okdata。先比单价和计费规则：失败扣不扣费、空结果扣不扣费、价格是不是公开的。
- **自己的号、自己的后台数据**：用平台官方工具，任何第三方 MCP 都拿不到。

## 常见问题

### Claude 桌面版能直接连本机跑的小红书 MCP 吗？

不能当自定义连接器加。Claude 的自定义连接器是从 Anthropic 云端连过来的，访问不到你电脑上的 localhost。在同一台电脑上用 Claude Code、Cursor 或豆包工作接本地服务器更直接。

### 有没有不用登录就能读小红书的 MCP？

开源的小红书 MCP 和 Agent 工具包一般都要登录小红书；只做链接解析的开源工具不用登录，但只能按链接处理，不能搜索，也不读评论。托管数据 MCP（包括 okdata）只要服务商的 key，不用你的小红书账号。

### 能让 AI 读公众号文章的 MCP 有哪些？

截至 2026-11-12，开源的读取方案基本都停了。还能用的是托管 MCP：在 okdata，Agent 可以先用[公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/)找到号，再列历史文章、用[文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/)读全文，一篇 $0.022。

### 托管 MCP 一次 Agent 会话大概花多少钱？

看调了哪些接口。在 okdata，查接口和看价格不花钱，只有 `call` 和 `collect_items` 收费：小红书笔记搜索调 10 次，一共 $0.45。请求到了平台的空结果和出错也照常计费，预算要留出来。

### 自部署和托管能一起用吗？

能，一个客户端可以同时连多个 MCP 服务器。常见的搭配是用自部署的小红书 MCP 管自己的账号，用托管 MCP 做竞品和关键词调研。

## 提到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.search.notes`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.list.note_comments`：$0.06/次 · 每页约 10 条评论
- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.search.videos`：$0.022/次 · 每页约 7 条视频
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.list.video_comments`：$0.0025/次 · 每页约 20 条评论
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.list.account_articles`：$0.028/次 · 每页约 10 篇文章
- [公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/) `wechat_mp.get.article`：$0.022/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [WorkBuddy 里怎么接抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/workbuddy-douyin-xiaohongshu-wechat-data/)
- [怎么让豆包读到抖音、小红书的数据？](https://okdata.online/zh/answers/doubao-douyin-xiaohongshu-data/)

## 资料来源

- [What is the Model Context Protocol (MCP)?](https://modelcontextprotocol.io/docs/getting-started/intro) (读取于 2026-11-12)
- [Model Context Protocol specification 2026-07-28: Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports) (读取于 2026-11-12)
- [Claude Code: Connect Claude Code to tools via MCP](https://code.claude.com/docs/en/mcp) (读取于 2026-11-12)
- [Getting started with custom connectors using remote MCP (Claude Help Center)](https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp) (读取于 2026-11-12)
- [Cursor Docs: Model Context Protocol](https://cursor.com/docs/mcp) (读取于 2026-11-12)
- [豆包工作帮助中心：插件](https://www.doubao.com/work/docs/zh-cn/articles/705018132598-plugins) (读取于 2026-11-12)
- [WorkBuddy 文档：连接器](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Connector) (读取于 2026-11-12)
- [小红书用户服务协议](https://agree.xiaohongshu.com/h5/terms/ZXXY20220331001/-1) (读取于 2026-11-12)
- [okdata 文档：MCP](https://okdata.online/zh/docs/mcp/) (读取于 2026-11-12)

## 其他对比

- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [X（推特）数据接口怎么选：官方按量付费 API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/x-twitter-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [抖音评论采集用什么？官方接口、第三方 API、开源爬虫、采集工具 4 类方案怎么选（2026）](https://okdata.online/zh/compare/douyin-comment-scraping/)
- [抖音数据接口有哪些？官方开放平台、第三方 API、开源爬虫 4 类方案怎么选（2026）](https://okdata.online/zh/compare/douyin-data-apis/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)
- [小红书数据接口有哪些？官方开放平台、第三方 API、开源爬虫 4 类方案怎么选（2026）](https://okdata.online/zh/compare/xiaohongshu-data-apis/)
