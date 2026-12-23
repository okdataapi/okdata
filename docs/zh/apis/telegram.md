# Telegram API

> 公开频道和频道消息。

网页版：https://okdata.online/zh/apis/telegram/

7 个接口，每次 $0.0025。地区：海外。不需要Telegram账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Telegram 频道资料](https://okdata.online/zh/apis/telegram/channels/get/) | `telegram.get.channel` | Account | $0.0025/次 |
| [Telegram 频道消息](https://okdata.online/zh/apis/telegram/channels/messages/list/) | `telegram.list.channel_messages` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [Telegram 单条消息](https://okdata.online/zh/apis/telegram/messages/get/) | `telegram.get.message` | Post | $0.0025/次 |
| [Telegram 频道内搜索](https://okdata.online/zh/apis/telegram/channels/messages/search/) | `telegram.channels.messages.search` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [Telegram 群组资料](https://okdata.online/zh/apis/telegram/groups/get/) | `telegram.get.group` | Account | $0.0025/次 |
| [Telegram 相似频道](https://okdata.online/zh/apis/telegram/channels/related/) | `telegram.related.channels` | Account[] | $0.0025/次 · 每页约 10 个账号 |
| [Telegram 消息评论](https://okdata.online/zh/apis/telegram/messages/comments/list/) | `telegram.list.message_comments` | Comment[] | $0.0025/次 · 每页约 50 条评论 |

## 适合做什么

- 竞品监控: `telegram.get.channel`, `telegram.list.channel_messages`, `telegram.channels.messages.search`, `telegram.get.group`, `telegram.related.channels`
- 找博主: `telegram.get.channel`, `telegram.related.channels`
- 内容调研: `telegram.list.channel_messages`, `telegram.get.message`, `telegram.channels.messages.search`, `telegram.get.group`
- 口碑分析: `telegram.list.message_comments`
