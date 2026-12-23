# Rumble API

> The video platform: one video with views, votes, comments and length, video search, the trending list for a period, a channel's videos and profile, and a video's comments.

Canonical page: https://okdata.online/apis/rumble/

6 endpoints, $0.0035 per call. Region: Global. No Rumble login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Rumble video details](https://okdata.online/apis/rumble/videos/get/) | `rumble.get.video` | Post | $0.0035 per call |
| [Rumble video search](https://okdata.online/apis/rumble/videos/search/) | `rumble.search.videos` | Post[] | $0.0035 per call · about 10 videos per page |
| [Rumble trending videos](https://okdata.online/apis/rumble/videos/trending/) | `rumble.trending.videos` | Post[] | $0.0035 per call · about 10 videos per page |
| [A Rumble channel's videos](https://okdata.online/apis/rumble/channels/videos/list/) | `rumble.list.channel_videos` | Post[] | $0.0035 per call · about 10 videos per page |
| [Rumble video comments](https://okdata.online/apis/rumble/videos/comments/list/) | `rumble.list.video_comments` | Comment[] | $0.0035 per call · about 25 comments per page |
| [Rumble channel profile](https://okdata.online/apis/rumble/channels/get/) | `rumble.get.channel` | Account | $0.0035 per call |

## Good for

- Content research: `rumble.get.video`, `rumble.search.videos`, `rumble.list.channel_videos`
- Competitor monitoring: `rumble.get.video`, `rumble.list.channel_videos`, `rumble.get.channel`
- Trend research: `rumble.trending.videos`
- Word of mouth: `rumble.list.video_comments`
- Creator discovery: `rumble.get.channel`
