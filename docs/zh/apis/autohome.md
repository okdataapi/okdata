# 汽车之家 API

> 汽车资讯网站：文章搜索、文章和视频详情（带浏览和评论数），以及作者的作品列表。

网页版：https://okdata.online/zh/apis/autohome/

4 个接口，每次 $0.028。地区：中国大陆。不需要汽车之家账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [汽车之家文章搜索](https://okdata.online/zh/apis/autohome/articles/search/) | `autohome.articles.search` | Post[] | $0.028/次 · 每页约 10 篇文章 |
| [汽车之家文章详情](https://okdata.online/zh/apis/autohome/articles/get/) | `autohome.articles.get` | Post | $0.028/次 |
| [汽车之家视频详情](https://okdata.online/zh/apis/autohome/videos/get/) | `autohome.videos.get` | Post | $0.028/次 |
| [汽车之家作者作品列表](https://okdata.online/zh/apis/autohome/users/posts/list/) | `autohome.users.posts.list` | Post[] | $0.028/次 · 每页约 10 条帖子 |

## 适合做什么

- 口碑分析: `autohome.articles.search`
- 竞品监控: `autohome.articles.search`, `autohome.users.posts.list`
- 内容调研: `autohome.articles.search`, `autohome.articles.get`, `autohome.videos.get`
