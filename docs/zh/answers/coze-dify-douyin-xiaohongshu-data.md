网页版：https://okdata.online/zh/answers/coze-dify-douyin-xiaohongshu-data/

# 扣子（Coze）或 Dify 工作流里，怎么不用 Cookie 拿到抖音、小红书数据？

> 扣子、Dify 的很多抖音、小红书采集模板要贴 Cookie，过几天就失效。换成一个 API key 的自定义工具：用哪些接口、多少钱、怎么先测一遍。

**简短回答：**Dify 直接在插件市场装 okdata 插件，填上 key 就有小红书笔记搜索、抖音视频搜索等现成工具，也可以导入它的 OpenAPI 描述文件当自定义工具；扣子用同样的 HTTP 接口创建插件，key 放在请求头里；两边也都能直接添加 MCP 服务，工具自动同步。全程不用你提供 Cookie；抖音账号的最新视频每页 $0.0025，小红书博主的笔记每页 $0.035。

扣子上流行的那种工作流是这样的：贴上 10 个对标账号的链接，把它们最新的抖音视频和小红书笔记采集进飞书表格，再让模型挑表现好的二创。多数教程的第一步都是"从浏览器复制 Cookie 粘贴到这里"。能用几天，Cookie 一过期，采集节点就什么也拿不到，整条工作流照样显示"运行成功"，表格却是空的。把这一个节点换成带 key 的接口调用，问题就彻底解决了。

## 工作流需要的接口

- [抖音账号信息](/zh/apis/douyin/users/get/)：传入主页链接或 `v.douyin.com` 分享链接，返回账号信息，包括 sec_uid（以 `MS4wLjABAAAA` 开头）。作品列表接口要的是这个 ID，不是 App 里显示的抖音号。
- [抖音账号作品列表](/zh/apis/douyin/users/videos/list/)：最新视频，带点赞、评论、转发，每页约 20 条。
- [小红书博主笔记列表](/zh/apis/xiaohongshu/users/notes/list/)：最新笔记，每页约 20 条，用主页链接里的 ID 查询。

每个抖音账号的 sec_uid 查一次，存在表格里；之后每天只调作品列表接口。

## 注册成工具

- **Dify：** 最省事的是在插件市场搜 okdata，装上[插件](https://marketplace.dify.ai/plugin/okdata/okdata)后授权填 key，小红书笔记搜索、抖音视频搜索、抖音热搜等工具直接拖进工作流。想自己挑接口的话：工具 → 自定义 → 创建，从 `https://okdata.online/openapi.json` 导入描述文件，鉴权选 API Key，请求头 `Authorization`，类型 Bearer。只保留你用到的三四个接口，免得模型选错。
- **扣子（12 月 11 日起叫 TRAE 轻量版）：** 资源库 → +资源 → 插件，选「云侧插件 - 基于已有服务创建」，URL 填 `https://api.okdata.online`，授权方式选 Service，位置 Header，参数名 `Authorization`，值填 `Bearer okd_...`。每个接口建一个工具，输入参数放 `id`、`fields` 和 `cursor`，试运行通过再发布。
- **两边都能直接接 MCP：** 地址填 `https://api.okdata.online/mcp`，工具会自动同步过来，不用一个个建。扣子新建插件时类型选 MCP，授权和上面一样；Dify 在「工具」的 MCP 页添加（只支持 HTTP 传输），在高级选项的自定义请求头里加 `Authorization`，值是 `Bearer`、一个空格再加 key。Dify 的服务器标识建好后别改，应用是按标识找工具的，改了以后用过它的应用里这些工具会失效。

两个平台逐步截图式的配置见[集成页](/zh/integrations/)。

## 对标账号采集的费用

| 运行 | 调用次数 | 费用 |
|---|---|---|
| 一次性查 10 个抖音账号的 sec_uid | 10 | $0.025 |
| 每天：抖音 10 个 + 小红书 10 个账号，各取第一页 | 20 | $0.375 |
| 30 天 | 600 | $11.25 |

## 先测一下

```bash
curl -G "https://api.okdata.online/v1/douyin/list/user_videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d id=MS4wLjABAAAA... \
  -d fields=id,url,text,published_at,metrics.likes,metrics.comments
```

这条能返回视频，插件或自定义工具也就能用。

## 注意事项

- 出错时返回带 `code` 和 `message` 的 JSON；请求到了平台的出错照常计费。给 `ok` 以外的情况加一个分支，别让空表格看起来像"今天没人发"。
- 抖音主页可以置顶旧视频，在代码节点里按 `published_at` 重新排序。
- 小红书不公开浏览量，`metrics.views` 为空。
- 扣子改名后网址从 coze.cn 换成 lite.trae.cn，旧网址在 2027 年 1 月 7 日前自动跳转，已有的 API 地址不受影响，插件入口也还在资源库里。
- MCP 服务更新工具列表时，如果某个工具被删掉或改过，用到它的应用会出错，Dify 文档专门提醒过。工作流上线前把要用的工具试跑一遍。
- 拿到的只有公开内容。参考别人的内容做二创是你的决定，照搬原文就不太好了。

## 其他做法

扣子插件商店里有抖音、小红书插件，有的免费，有的要你的 Cookie，那就又回到了老问题。飞书自带的自动化也能调 HTTP 接口。如果只是每周看一次 10 个账号，一个人加一张表格也完全够用。各个工作流工具的接法见[集成页](/zh/integrations/)。

## 用到的接口

- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) `douyin.users.get`：$0.0025/次
- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么用 AI 每天自动生成竞品在小红书、抖音的发布日报？](https://okdata.online/zh/answers/ai-competitor-daily-report/)
- [每天盯 50 个竞品账号的更新，要花多少钱？](https://okdata.online/zh/answers/competitor-accounts-tracking-cost/)
- [做竞品监控，有没有能同时拿抖音、小红书、B站数据的 API 服务？](https://okdata.online/zh/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://juejin.cn/post/7511893796084498459
- https://github.com/xpzouying/xiaohongshu-mcp/issues/315

更新于 2026-12-22
