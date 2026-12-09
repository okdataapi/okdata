# Twitch API

> Live streaming: whether a streamer is live now, with viewers, stream title, game and start time, and single clips with views and a playable link.

Canonical page: https://okdata.online/apis/twitch/

2 endpoints, $0.004 per call. Region: Global. No Twitch login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Twitch clip detail](https://okdata.online/apis/twitch/clips/get/) | `twitch.clips.get` | Post | $0.004 per call |
| [Twitch streamer live status](https://okdata.online/apis/twitch/live/users/get/) | `twitch.live.users.get` | LiveRoom | $0.004 per call |

## Good for

- Content research: `twitch.clips.get`
- Competitor monitoring: `twitch.live.users.get`
- Creator discovery: `twitch.live.users.get`
