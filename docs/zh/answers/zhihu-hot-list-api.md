网页版：https://okdata.online/zh/answers/zhihu-hot-list-api/

# 知乎热榜有接口吗？怎么定时抓下来？

> 不登录知乎，一次拿到当前热榜约 30 个问题的排名、热度和问题链接。实跑数据、单价，以及怎么每小时存一份、接着拉回答。

**简短回答：**有。okdata 社媒数据 API 的知乎热榜接口一次返回当前热榜约 30 个问题，带排名、热度和问题链接，$0.0025 一次，不用登录知乎。每小时抓一次，一天 24 次是 $0.06。想看某个问题下大家怎么答，再用问题 ID 拉回答列表。

知乎热榜上的题目，往往是当天大家正在吵的那件事。做选题、盯舆情、给内容团队发早报，都想把它定时存下来。网页上能看，但知乎官方不提供热榜的开放接口，自己写爬虫又要处理登录和风控。

## 返回什么

调[知乎热榜](/zh/apis/zhihu/trends/list/)不用传任何参数，整张榜一次返回，不用翻页。每条有：

- `rank`：排名
- `name`：问题标题
- `heat`：热度，就是知乎热榜上显示的「万热度」换算成的整数
- `url`：问题链接，`/question/` 后面的数字是问题 ID

数据来自最多 10 分钟前的快照，盯热榜够用。不想写代码，可以先在[知乎热榜实时页](/zh/tools/hot-search/zhihu/)看一眼长什么样。

## 实跑一次

2026 年 11 月 29 日抓了一次，返回 30 个问题，花了 $0.002。第 1 名是「大众汽车与工会薪资谈判仅持续2小时就宣告失败的根本原因是什么？」，热度 11,250,000；第 2 名热度 6,320,000，第 30 名 780,000。前三名里还有「肯德基为什么总想下架吮指原味鸡？」，这个问题 ID 是 40153529，是好几年前的老问题又被顶了上来。老问题回榜在知乎很常见，所以按问题 ID 去重比按标题去重更靠谱。

## 接着拉回答

| 要什么 | 接口 | 价格 |
|---|---|---|
| 当前热榜 | [知乎热榜](/zh/apis/zhihu/trends/list/) | $0.0025 |
| 问题详情：关注数、浏览数 | [知乎问题详情](/zh/apis/zhihu/questions/get/) | $0.0025 |
| 问题下的回答 | [知乎问题回答](/zh/apis/zhihu/questions/answers/list/) | $0.0025 |

从 `url` 里取出问题 ID，交给回答接口，就能拿到高赞回答的正文和赞同数，适合让大模型总结「这件事知乎上主流看法是什么」。

## 定时存档

写个定时任务每小时调一次，把整张榜加上抓取时间写进表里。几天后就能看出一个问题在榜上待了多久、热度什么时候见顶。同时想看微博、百度、抖音的榜，可以看[一个接口拿全网热榜](/zh/answers/china-hot-lists-one-api/)。注册送试用额度。

## 用到的接口

- [知乎热榜](https://okdata.online/zh/apis/zhihu/trends/list/) `zhihu.trends.list`：$0.0025/次 · 每页约 30 条榜单
- [知乎问题详情](https://okdata.online/zh/apis/zhihu/questions/get/) `zhihu.questions.get`：$0.0025/次
- [知乎问题回答](https://okdata.online/zh/apis/zhihu/questions/answers/list/) `zhihu.questions.answers.list`：$0.0025/次 · 每页约 20 条帖子

## 更多知乎内容

- [知乎 API](https://okdata.online/zh/apis/zhihu/)
- [知乎一个问题下的回答怎么批量导出？能拿到全部吗？](https://okdata.online/zh/answers/zhihu-question-answers-export/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [热榜接口](https://okdata.online/zh/roles/trends-list/)
- [知乎热榜：今日榜单](https://okdata.online/zh/tools/hot-search/zhihu/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-29）：

- https://okdata.online/zh/apis/zhihu/trends/list/

更新于 2026-11-29
