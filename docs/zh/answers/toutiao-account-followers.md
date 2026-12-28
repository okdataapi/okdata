网页版：https://okdata.online/zh/answers/toutiao-account-followers/

# 怎么查一个头条号的粉丝数？有接口能批量查吗？

> 输入头条号的用户 ID 或主页链接，返回名称、简介、认证、粉丝数和总获赞，粉丝还能拆成头条和西瓜视频两部分。一次多少钱、怎么批量查、怎么每天记录涨粉。

**简短回答：**把头条号的用户 ID 或主页链接交给 okdata 的头条号资料接口，就能拿到名称、简介、认证、粉丝数和总获赞，$0.0025 一次，不用登录头条。完整数据里还会把粉丝拆成头条和西瓜视频两部分，并给出视频数和发文属地。一次查 100 个账号是 $0.25，每天跑一次就是一张涨粉表。

找头条号合作、做竞品监控，或者给客户出账号报告，都要先知道粉丝有多少。头条 App 里点进主页能看到，但一次只能看一个，也没法记下每天的变化。

## 拿到用户 ID

头条号主页链接长这样：`toutiao.com/c/user/51050126444/`，`/user/` 后面那串数字就是用户 ID。App 里分享出来的 `toutiao.com/c/user/token/…` 链接也能直接用，第一次会慢一点，之后会记住对应的 ID。文章作者的 author.id 也是同一个 ID。

## 返回什么

| 数据 | 接口 | 价格 |
|---|---|---|
| 账号资料：名称、简介、认证、粉丝、总获赞 | [头条号资料](/zh/apis/toutiao/users/get/) | $0.0025 |
| 单篇文章：正文、阅读、评论 | [头条文章](/zh/apis/toutiao/articles/get/) | $0.0025 |

粉丝数是头条主页上显示的那个数。传 `view: "full"` 会在 ext 里多给几项：头条粉丝和西瓜视频粉丝各多少、视频数、发文属地。

## 实跑一次

2026 年 11 月 29 日查了山东广播电视台的「闪电新闻」（用户 ID 51050126444）：粉丝 5,593,006，总获赞 91,074,885，一次花了 $0.002。

## 批量和每天记录

把要盯的账号 ID 放进一个列表，脚本挨个调一次，结果追加到 CSV，每行写上日期。每天跑一次，一周后就能看出谁在涨、谁在掉。也可以通过 MCP 接进 Claude、扣子或 Dify，直接问「这 20 个头条号谁的粉丝最多」。注册送试用额度。

## 用到的接口

- [头条号资料](https://okdata.online/zh/apis/toutiao/users/get/) `toutiao.users.get`：$0.0025/次
- [头条文章详情](https://okdata.online/zh/apis/toutiao/articles/get/) `toutiao.articles.get`：$0.0025/次
- [头条热榜](https://okdata.online/zh/apis/toutiao/trends/list/) `toutiao.trends.list`：$0.0025/次 · 每页约 50 条榜单

## 更多今日头条内容

- [今日头条 API](https://okdata.online/zh/apis/toutiao/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [热榜接口](https://okdata.online/zh/roles/trends-list/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [头条热榜：今日榜单](https://okdata.online/zh/tools/hot-search/toutiao/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-29）：

- https://okdata.online/zh/apis/toutiao/users/get/

更新于 2026-11-29
