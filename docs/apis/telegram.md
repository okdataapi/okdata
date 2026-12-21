# Telegram API

> Public channels and their messages.

Canonical page: https://okdata.online/apis/telegram/

4 endpoints, $0.0025 per call. Region: Global. No Telegram login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Telegram channel profile](https://okdata.online/apis/telegram/channels/get/) | `telegram.get.channel` | Account | $0.0025 per call |
| [Telegram channel messages](https://okdata.online/apis/telegram/channels/messages/list/) | `telegram.list.channel_messages` | Post[] | $0.0025 per call · about 20 posts per page |
| [Telegram message detail](https://okdata.online/apis/telegram/messages/get/) | `telegram.get.message` | Post | $0.0025 per call |
| [Telegram search in a channel](https://okdata.online/apis/telegram/channels/messages/search/) | `telegram.channels.messages.search` | Post[] | $0.0025 per call · about 20 posts per page |

## Good for

- Competitor monitoring: `telegram.get.channel`, `telegram.list.channel_messages`, `telegram.channels.messages.search`
- Creator discovery: `telegram.get.channel`
- Content research: `telegram.list.channel_messages`, `telegram.get.message`, `telegram.channels.messages.search`
