Canonical page: https://okdata.online/answers/telegram-bot-api-limits-pricing/

# Is the Telegram Bot API free, and what are its rate limits?

> The Telegram Bot API costs nothing. Its limits: about 1 message a second per chat, 20 a minute in a group, 30 a second for broadcasts, 20 MB downloads, and no channel history.

**Short answer: **Yes, the Telegram Bot API is free, and okdata only comes in for what a bot cannot read: Telegram lets bots message their users at no cost within about 1 message a second per chat, 20 a minute in a group and about 30 a second for broadcasts, but a bot only receives posts from channels it is a member of and has no call for reading a channel's earlier messages. To read any public channel by its handle, okdata charges $0.0025 per page of 20 messages, so 1,000 messages cost $0.125.

Most Telegram projects start with a bot: a support bot, an alert bot, a bot that posts to your own channel. For those, the Bot API is free and the limits are about how fast you send. The limits that catch people out are about reading: a bot cannot look into channels it has not joined, and it cannot scroll back.

## Telegram Bot API limits, from Telegram's docs (read 18 Dec 2026)

| What | Limit or price | Where it says so |
|---|---|---|
| Messaging your bot's users | No cost | [Bots FAQ](https://core.telegram.org/bots/faq) |
| Messages to one chat | About 1 a second; short bursts pass, then 429 errors | Bots FAQ |
| Messages in a group | 20 a minute | Bots FAQ |
| Broadcasts to many users | About 30 a second | Bots FAQ |
| Paid broadcasts | Up to 1,000 a second, at 0.1 Stars per message above the free 30 a second, charged only for messages that go out; the bot needs at least 100,000 Stars on its balance and 100,000 monthly active users | Bots FAQ |
| Downloading a file with `getFile` | Up to 20 MB | [Bot API](https://core.telegram.org/bots/api) |
| Uploading a file | Up to 50 MB (photos up to 10 MB) | Bot API |
| Your own local Bot API server | Uploads up to 2,000 MB, downloads with no size limit | Bot API |
| Updates waiting to be fetched | Kept no longer than 24 hours | Bot API |
| What a bot receives | Service messages, its private chats, and all messages from channels where it is a member; in groups, what privacy mode allows | Bots FAQ |

## What the Bot API will not do

The Bot API reference has no method for reading a chat's earlier messages. A bot learns about channel posts as `channel_post` updates, only for channels it belongs to, and only from the time it is there. So a bot cannot read a competitor's channel, and it cannot backfill a year of posts from a channel you just added it to. Updates you do not collect within 24 hours are dropped.

Telegram's other official route is the MTProto API, also free of charge. It runs on a user account: you register an api_id at my.telegram.org, and each phone number can have one. Telegram says accounts that log in through unofficial API clients are automatically put under observation, and that flooding, spamming or faking subscriber and view counts gets an account banned for good. Its [API terms](https://core.telegram.org/api/terms) also forbid using data obtained from Telegram to train AI models ([obtaining an api_id](https://core.telegram.org/api/obtaining_api_id)).

One Telegram developer product does cost dollars: the [Gateway API](https://core.telegram.org/gateway) for sending verification codes, at $0.01 per delivered code.

## When to use which

- **Sending alerts, answering users, posting to your own channel:** the Bot API, free.
- **Watching channels you own or can add a bot to:** the Bot API, collecting `channel_post` updates as they arrive and storing them yourself.
- **Reading public channels you do not control, or their older posts:** [Telegram channel messages](/apis/telegram/channels/messages/list/) on okdata takes the handle and returns posts newest first with text, time, views and images, and [channel profile](/apis/telegram/channels/get/) returns the name, description and subscriber count for $0.0025. Public channels only; private channels and groups are not available.

## What reading costs on okdata

| Job | Bot API | okdata |
|---|---|---|
| The last 1,000 posts of a public channel you are not in | Not possible | $0.125 (50 pages) |
| The 20 newest posts from 30 channels every morning for a month | Only channels your bot has joined, from the day it joined | $2.25 |

On 18 December 2026 one call for the @telegram channel returned 20 posts, from 26 August 2026 back to 14 May 2026, each with its view count, and was charged $0.0025.

```bash
curl -G "https://api.okdata.online/v1/telegram/list/channel_messages" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d username=telegram
```

New accounts usually get $0.20 of trial credit, and the same key reads X, TikTok and Reddit when Telegram is one channel among several in your research.

## Related

- [Read a public Telegram channel's messages without a bot or a login](/answers/telegram-channel-messages-api/): fields, paging and a morning job in Python.
- [Official APIs or a data API?](/compare/official-apis-vs-data-apis/) How they compare on access, limits and price.

## Endpoints used

- [Telegram channel messages](https://okdata.online/apis/telegram/channels/messages/list/) `telegram.channels.messages.list`: $0.0025 per call · about 20 posts per page
- [Telegram channel profile](https://okdata.online/apis/telegram/channels/get/) `telegram.channels.get`: $0.0025 per call

## More about Telegram

- [Telegram API](https://okdata.online/apis/telegram/)
- [How do I read a public Telegram channel's messages through an API without a bot or a user login?](https://okdata.online/answers/telegram-channel-messages-api/)

## Sources

- [Telegram: Bots FAQ](https://core.telegram.org/bots/faq) (read 2026-12-18)
- [Telegram Bot API reference](https://core.telegram.org/bots/api) (read 2026-12-18)
- [Telegram: Creating your Telegram Application (api_id)](https://core.telegram.org/api/obtaining_api_id) (read 2026-12-18)
- [Telegram API Terms of Service](https://core.telegram.org/api/terms) (read 2026-12-18)
- [Telegram Gateway API](https://core.telegram.org/gateway) (read 2026-12-18)

Where people asked this (read 2026-12-18): 

- https://core.telegram.org/bots/faq
- https://core.telegram.org/bots/api

Updated 2026-12-18
