网页版：https://okdata.online/zh/answers/telegram-bot-api-limits-pricing/

# Telegram Bot API 收费吗？发消息和读频道有哪些限制？

> Telegram Bot API 不收费。限制在于：单个聊天每秒约 1 条，群里每分钟 20 条，群发每秒约 30 条，下载文件 20 MB 封顶，读不了频道的历史消息。

**简短回答：**Telegram Bot API 免费，okdata 只在机器人读不到的地方派上用场：Telegram 允许机器人免费给用户发消息，限速是单个聊天每秒约 1 条、群里每分钟 20 条、群发每秒约 30 条；但机器人只能收到它加入了的频道的新帖子，也没有读取历史消息的接口。想按频道用户名读任意公开频道，okdata 每页 20 条消息 $0.0025，1000 条是 $0.125。

做海外用户的团队，很多把 Telegram 当成社群和客服阵地：出海 App 用机器人发通知，跨境卖家在频道里发上新，社群运营要盯着同行频道在发什么。前两件事用 Bot API 就够了，而且免费，限制只在发送速度上。真正容易踩坑的是“读”：机器人看不到没加入的频道，也翻不了旧消息。

## Telegram Bot API 的限制（官方文档，2026 年 12 月 18 日读取）

| 项目 | 限制或价格 | 出处 |
|---|---|---|
| 给机器人的用户发消息 | 不收费 | [Bots FAQ](https://core.telegram.org/bots/faq) |
| 同一个聊天 | 每秒约 1 条，短时突发可以，持续超了会收到 429 错误 | Bots FAQ |
| 群里发消息 | 每分钟 20 条 | Bots FAQ |
| 群发给大量用户 | 每秒约 30 条 | Bots FAQ |
| 付费群发 | 最高每秒 1000 条，超出免费的每秒 30 条的部分每条 0.1 Stars，只对成功发出的消息收费；机器人余额要有至少 10 万 Stars，月活至少 10 万 | Bots FAQ |
| 用 `getFile` 下载文件 | 最大 20 MB | [Bot API 文档](https://core.telegram.org/bots/api) |
| 上传文件 | 最大 50 MB（图片 10 MB） | Bot API 文档 |
| 自建本地 Bot API 服务器 | 上传最大 2000 MB，下载不限大小 | Bot API 文档 |
| 待取的更新（updates） | 最多保留 24 小时 | Bot API 文档 |
| 机器人能收到什么 | 服务消息、和用户的私聊、它所在频道的全部消息；群里能收到什么取决于隐私模式 | Bots FAQ |

## Bot API 做不到的事

Bot API 文档里没有读取聊天历史消息的方法。机器人只能以 `channel_post` 更新的形式收到频道新帖，前提是它在这个频道里，而且只从它加入之后开始。所以它读不了同行的频道，也补不回一个刚加进去的频道过去一年的帖子。24 小时内没取走的更新会被丢掉。

Telegram 另一条官方路线是 MTProto API，同样免费，但要用个人账号登录：在 my.telegram.org 申请 api_id，一个手机号只能有一个。官方写明，用非官方客户端登录的账号会被自动列入观察，刷屏、发垃圾消息、刷订阅数和浏览量会被永久封号。它的 [API 条款](https://core.telegram.org/api/terms)还禁止用从 Telegram 获取的数据训练 AI 模型（另见[申请 api_id 的说明](https://core.telegram.org/api/obtaining_api_id)）。

Telegram 也有按美元收费的开发者产品：发验证码的 [Gateway API](https://core.telegram.org/gateway)，每条成功送达的验证码 $0.01。

## 什么情况用什么

- **发通知、回复用户、往自己的频道发帖**：Bot API，免费。
- **盯自己的频道，或者能把机器人拉进去的频道**：Bot API，收 `channel_post` 更新，自己存下来。
- **读不归你管的公开频道，或者翻它的旧帖**：用 okdata 的 [Telegram 频道消息](/zh/apis/telegram/channels/messages/list/)，传频道用户名，按时间从新到旧返回帖子，带正文、时间、浏览量和图片；[频道资料](/zh/apis/telegram/channels/get/)返回名称、简介和订阅数，每次 $0.0025。只支持公开频道，私有频道和群组拿不到。

## 在 okdata 上读频道要多少钱

| 任务 | Bot API | okdata |
|---|---|---|
| 一个没加入的公开频道的最近 1000 条帖子 | 做不到 | $0.125（50 页） |
| 每天早上看 30 个频道各最新 20 条，连续一个月 | 只能看机器人加入了的频道，从加入那天算起 | $2.25 |

2026 年 12 月 18 日，我们对 @telegram 频道调用一次，返回 20 条帖子，时间从 2026 年 8 月 26 日往前到 5 月 14 日，每条带浏览量，扣费 $0.0025。

```bash
curl -G "https://api.okdata.online/v1/telegram/list/channel_messages" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d username=telegram
```

新注册的账户一般自带 $0.20 试用额度。同一把 key 也能查抖音、小红书、公众号，海外这边还有 X、TikTok、Reddit，Telegram 只是你要看的渠道之一时，不用再多对接一家。

## 相关

- [不用机器人、不用登录，读公开 Telegram 频道的消息](/zh/answers/telegram-channel-messages-api/)：字段、翻页和一个每天早上跑的 Python 脚本。
- [官方 API 还是数据 API？](/zh/compare/official-apis-vs-data-apis/)：两者在准入、限制和价格上的对比。

## 用到的接口

- [Telegram 频道消息](https://okdata.online/zh/apis/telegram/channels/messages/list/) `telegram.channels.messages.list`：$0.0025/次 · 每页约 20 条帖子
- [Telegram 频道资料](https://okdata.online/zh/apis/telegram/channels/get/) `telegram.channels.get`：$0.0025/次

## 更多Telegram内容

- [Telegram API](https://okdata.online/zh/apis/telegram/)
- [不建机器人、不登录账号，怎么用 API 读取公开 Telegram 频道的消息？](https://okdata.online/zh/answers/telegram-channel-messages-api/)

## 资料来源

- [Telegram：Bots FAQ](https://core.telegram.org/bots/faq) (读取于 2026-12-18)
- [Telegram Bot API 文档](https://core.telegram.org/bots/api) (读取于 2026-12-18)
- [Telegram：Creating your Telegram Application（api_id）](https://core.telegram.org/api/obtaining_api_id) (读取于 2026-12-18)
- [Telegram API Terms of Service](https://core.telegram.org/api/terms) (读取于 2026-12-18)
- [Telegram Gateway API](https://core.telegram.org/gateway) (读取于 2026-12-18)

这个问题出现过的地方（读取于 2026-12-18）：

- https://core.telegram.org/bots/faq
- https://core.telegram.org/bots/api

更新于 2026-12-18
