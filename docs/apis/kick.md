# Kick API

> The live streaming platform: whether a channel is live now with viewers, title and category, a channel's follower count, and replays and clips by link.

Canonical page: https://okdata.online/apis/kick/

4 endpoints, $0.005 per call. Region: Global. No Kick login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Kick streamer live status](https://okdata.online/apis/kick/live/users/get/) | `kick.get.user_live` | LiveRoom | $0.005 per call |
| [Kick channel follower count](https://okdata.online/apis/kick/users/get/) | `kick.get.user` | Account | $0.005 per call |
| [Kick replay (VOD)](https://okdata.online/apis/kick/videos/get/) | `kick.get.video` | Post | $0.005 per call |
| [Kick clip](https://okdata.online/apis/kick/clips/get/) | `kick.get.clip` | Post | $0.005 per call |

## Good for

- Competitor monitoring: `kick.get.user_live`, `kick.get.user`
- Creator discovery: `kick.get.user_live`, `kick.get.user`
- Content research: `kick.get.video`, `kick.get.clip`
