# Naver API

> 韩国最大的门户网站：博客搜索（含全文和文中提到的店铺地点）、文章详情和评论。

网页版：https://okdata.online/zh/apis/naver/

3 个接口，每次 $0.0035 到 $0.06。地区：海外。不需要Naver账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Naver 博客搜索](https://okdata.online/zh/apis/naver/posts/search/) | `naver.posts.search` | Post[] | $0.0035/次 · 每页约 10 条帖子 |
| [Naver 博客文章详情](https://okdata.online/zh/apis/naver/posts/get/) | `naver.posts.get` | Post | $0.0035/次 |
| [Naver 博客评论](https://okdata.online/zh/apis/naver/posts/comments/list/) | `naver.posts.comments.list` | Comment[] | $0.06/次 · 每页约 20 条评论 |

## 适合做什么

- 口碑分析: `naver.posts.search`, `naver.posts.get`, `naver.posts.comments.list`
- 内容调研: `naver.posts.search`, `naver.posts.get`
