网页版：https://okdata.online/zh/answers/tiktok-video-search-api/

# 有没有能按关键词搜索 TikTok 视频的 API？

> 用代码按关键词搜 TikTok 视频，每条带播放、点赞、评论和分享数：用哪个接口、每页多少钱、curl 示例，以及搜索做不到的事。

**简短回答：**有。okdata 的 TikTok 视频搜索（/v1/tiktok/search/videos）传一个关键词，每次调用 $0.0025，返回一页约 30 条公开视频，带文案、作者、播放、点赞、评论和分享数。1,000 条视频需要 34 次调用，共 $0.085，不需要 TikTok 账号，也不用申请审核。

假设你在做一个防晒品牌的海外投放，想知道这周 TikTok 上搜 sunscreen review 会出来哪些视频、是谁拍的、播放多少。在 App 里翻十分钟、截一堆图也能看个大概。换成 API，一次请求就拿到同样的列表，而且是结构化数据，直接进表格或者交给模型分析。

## 用哪个接口

[TikTok 视频搜索](/zh/apis/tiktok/videos/search/)只有一个必填参数 `query`，写法和在 TikTok 搜索框里输入的一样，英文、西语、印尼语都可以。`sort` 选填：`relevance`（默认，按相关度）或 `most_liked`（按点赞）。每条视频返回：

- `text`（文案）、`hashtags`、`published_at` 和 `url`
- `author`：用户名、昵称、是否认证
- `metrics.views`、`metrics.likes`、`metrics.comments`、`metrics.shares`，以及收藏数 `metrics.favorites`
- 图文帖带 `images`；加 `view=full` 后，`ext` 里还有时长、背景音乐和地区

## 价格

| 需求 | 调用次数 | 费用 |
|---|---|---|
| 一页（约 30 条） | 1 | $0.0025 |
| 约 300 条 | 10 | $0.025 |
| 1,000 条 | 34 | $0.085 |

每一页返回时单独计费，翻几页付几页的钱。请求到了平台的失败调用也按一页计费。

## 试一下

```bash
curl -s -G "https://api.okdata.online/v1/tiktok/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=sunscreen review" \
  -d sort=most_liked \
  -d fields=id,url,text,published_at,author.username,metrics

# 下一页：把 page.next_cursor 作为 cursor 传回
curl -s -G "https://api.okdata.online/v1/tiktok/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=sunscreen review" -d sort=most_liked \
  --data-urlencode "cursor=<page.next_cursor>"
```

## 搜索做不到的事

- 没有国家和时间筛选。TikTok 只按相关度或点赞排序，传 `sort=latest` 也不保证最新的排前面。要看最近的内容，自己按 `published_at` 排序，把太旧的丢掉。
- 搜索结果里作者的粉丝数是空的。真正关心的博主，再用 [TikTok 账号信息](/zh/apis/tiktok/users/get/)查一下。
- TikTok 隐藏了播放量的视频，`metrics.views` 为 null，并在 `meta.unavailable` 里注明。
- 一个关键词能翻多少页由 TikTok 决定，`page.has_more` 为 false 时就停。

## 别的办法

- **TikTok 官方 Research API**：支持关键词、日期、地区查询，而且免费，但只开放给通过审核的非营利学术研究者。
- **TikTokApi 这类开源库**：靠真实浏览器去请求，不花钱，适合周末做个小项目。放到服务器上长期跑，常会碰到人机验证和空响应。
- **直接用 App**：只看二三十条视频的话，手机上搜一下最省事。

跨平台做一次完整的选题调研，可以参考[内容调研方案](/zh/solutions/content-research/)。TikTok 全部接口的价格见[价格页](/zh/pricing/)。

## 用到的接口

- [TikTok 视频搜索](https://okdata.online/zh/apis/tiktok/videos/search/) `tiktok.videos.search`：$0.0025/次 · 每页约 30 条视频

## 更多TikTok内容

- [TikTok API](https://okdata.online/zh/apis/tiktok/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么拉取 TikTok 创意中心热门广告，再到广告库里查某个品牌](https://okdata.online/zh/guides/tiktok-creative-center-top-ads/)
- [怎么按关键词批量采集 TikTok Shop 商品评价](https://okdata.online/zh/guides/tiktok-shop-product-reviews/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [通过 API 拿 1000 条 TikTok 视频或评论要多少钱？](https://okdata.online/zh/answers/tiktok-api-cost-per-1000/)
- [TikTok Research API 谁能申请？每天能调多少次？企业能用吗？](https://okdata.online/zh/answers/tiktok-research-api-access/)
- [TikTok Research API 只给高校研究者，企业要拿 TikTok 公开数据用什么？](https://okdata.online/zh/answers/tiktok-research-api-alternative/)
- [Node.js 智能体（Vercel AI SDK）怎么把 TikTok、YouTube 数据做成工具？](https://okdata.online/zh/answers/node-agent-tiktok-youtube-tools/)
- [TikTokApi 一直报 EmptyResponseException，有没有更稳的 TikTok 数据获取方式？](https://okdata.online/zh/answers/tiktokapi-emptyresponseexception/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/davidteather/TikTok-Api/issues/1206
- https://github.com/davidteather/TikTok-Api/issues/1039

更新于 2026-11-12
