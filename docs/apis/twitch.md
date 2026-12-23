# Twitch API

> Live streaming: whether a streamer is live now, with viewers, stream title, game and start time, and single clips with views and a playable link.

Canonical page: https://okdata.online/apis/twitch/

6 endpoints, $0.0035 to $0.005 per call. Region: Global. No Twitch login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Twitch clip detail](https://okdata.online/apis/twitch/clips/get/) | `twitch.clips.get` | Post | $0.005 per call |
| [Twitch streamer live status](https://okdata.online/apis/twitch/live/users/get/) | `twitch.live.users.get` | LiveRoom | $0.005 per call |
| [Twitch channel clips](https://okdata.online/apis/twitch/users/clips/list/) | `twitch.list.channel_clips` | Post[] | $0.0035 per call · about 10 posts per page |
| [Twitch live streams in a category](https://okdata.online/apis/twitch/categories/streams/list/) | `twitch.list.category_streams` | LiveRoom[] | $0.0035 per call · about 10 results per page |
| [Twitch top categories](https://okdata.online/apis/twitch/categories/trending/) | `twitch.trending.categories` | Trend[] | $0.0035 per call · about 10 board entries per page |
| [Twitch top live streams](https://okdata.online/apis/twitch/streams/trending/) | `twitch.trending.streams` | LiveRoom[] | $0.0035 per call · about 10 results per page |

## Good for

- Content research: `twitch.clips.get`, `twitch.list.channel_clips`
- Competitor monitoring: `twitch.live.users.get`
- Creator discovery: `twitch.live.users.get`, `twitch.list.channel_clips`, `twitch.list.category_streams`, `twitch.trending.streams`
- Trend research: `twitch.list.category_streams`, `twitch.trending.categories`, `twitch.trending.streams`
