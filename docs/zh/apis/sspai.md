# 少数派 API

> 国内数字生活和效率媒体：首页推荐文章和标签下的文章，带点赞和评论数。

网页版：https://okdata.online/zh/apis/sspai/

2 个接口，每次 $0.016 到 $0.06。地区：中国大陆。不需要少数派账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [少数派首页推荐文章](https://okdata.online/zh/apis/sspai/home/posts/list/) | `sspai.list.home_posts` | Post[] | $0.016/次 · 每页约 10 条帖子 |
| [少数派标签文章](https://okdata.online/zh/apis/sspai/tags/posts/list/) | `sspai.list.tag_posts` | Post[] | $0.06/次 · 每页约 20 条帖子 |

## 适合做什么

- 内容调研: `sspai.list.home_posts`, `sspai.list.tag_posts`
- 热点研究: `sspai.list.home_posts`
