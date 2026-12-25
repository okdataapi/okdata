网页版：https://okdata.online/zh/answers/douyin-sec-uid/

# 怎么从主页链接拿到抖音用户的 sec_uid？

> 抖音 sec_uid 是什么，为什么接口要它而不是抖音号，以及怎样从主页链接、分享短链或者这个人的任意一条视频里拿到它。

**简短回答：**把主页链接或 v.douyin.com 分享短链传给 okdata 的抖音账号信息接口，返回的 id 就是 sec_uid，同时附带粉丝数、获赞数和作品数，每次 $0.0025。这个用户的任意一条视频或搜索结果里，author.id 也是 sec_uid，很多时候你手上其实已经有了。

抖音给每个账号准备了好几个标识。主页上的抖音号是给人看的，而且可以改；数字 `uid` 是内部用的；`sec_uid` 是一长串以 `MS4wLjABAAAA` 开头的字符，抖音网页和 App 接口取主页、取作品都用它，大多数工具要的也是它。链接格式一变，或者短链跳转跟工具预期的不一样，爬虫就会报“提取 sec_user_id 失败”。最快的拿法，是用指向这个账号的任意链接查一次账号信息。

## 三种拿法

1. **从主页链接拿。**用 `url=https://www.douyin.com/user/MS4w...`（路径里本身就是 sec_uid），或者 App 主页分享按钮复制出来的 v.douyin.com 短链，调[抖音账号信息](/zh/apis/douyin/users/get/)。返回的 `id` 就是 sec_uid。
2. **从他的视频拿。**[视频详情](/zh/apis/douyin/videos/get/)返回的 `author.id` 就是作者的 sec_uid。手上只有视频链接时很好用。
3. **从搜索结果拿。**[视频搜索](/zh/apis/douyin/videos/search/)的每条结果里也有 `author.id`。

## 拿到之后做什么

[账号作品列表](/zh/apis/douyin/users/videos/list/)必须用 sec_uid 作为 `id`。以后不带链接再查账号信息，也用它。

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 主页链接转 sec_uid，并拿到账号数据 | 1 | $0.0025 |
| 再取最新 20 条作品 | 1 | $0.0025 |
| 100 个账号，两步都做 | 200 | $0.50 |

## 示例

```bash
curl -G "https://api.okdata.online/v1/douyin/get/user" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://v.douyin.com/iAbCdEf/' \
  --data-urlencode 'fields=id,name,username,followers,posts'
```

`id` 是 sec_uid，`username` 是 App 里显示的抖音号。

## 限制

- 只知道昵称的话，用[抖音用户搜索](/zh/apis/douyin/users/search/)：每条结果的 `id` 就是 sec_uid，一页约 30 个账号，$0.0025。只有抖音号的话，在 App 里打开主页用分享链接，或者找到这个账号的一条视频。
- sec_uid 转数字 uid 没有单独的接口；加 `view=full` 时，如果抖音提供，账号信息的 `ext.uid` 里会有。
- 被封或已注销的账号返回 `not_found`，这次调用照常计费。

## 其他办法

只有一个账号的话，用浏览器打开主页，地址栏里 `/user/` 后面那串就是 sec_uid。TikTokDownloader 等开源工具可以在本地从链接里提取，只要它们跟得上链接格式的变化就没问题。要批量跟踪很多账号，可以看[达人发现方案](/zh/solutions/creator-discovery/)。

## 用到的接口

- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) `douyin.users.get`：$0.0025/次
- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频
- [抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/) `douyin.videos.get`：$0.0025/次
- [抖音账号搜索](https://okdata.online/zh/apis/douyin/users/search/) `douyin.users.search`：$0.0025/次 · 每页约 30 个账号

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [抖音工具老提示 Cookie 失效，怎样才能不再依赖 Cookie？](https://okdata.online/zh/answers/douyin-cookie-expired/)
- [怎么获取一个抖音账号发布的全部视频？](https://okdata.online/zh/answers/douyin-creator-all-videos/)
- [扣子（Coze）或 Dify 工作流里，怎么不用 Cookie 拿到抖音、小红书数据？](https://okdata.online/zh/answers/coze-dify-douyin-xiaohongshu-data/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/streamneil/douyin-homepage-monitor-skill/issues/1
- https://github.com/linwenqiang/ai-workbench-3/issues/5

更新于 2026-12-12
