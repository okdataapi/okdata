# Snapchat API

> Public creator profiles with subscribers, the snaps in a creator's public story and highlights, and Spotlight videos with views and shares.

Canonical page: https://okdata.online/apis/snapchat/

5 endpoints, $0.0035 to $0.005 per call. Region: Global. No Snapchat login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Snapchat creator profile](https://okdata.online/apis/snapchat/users/get/) | `snapchat.get.user` | Account | $0.0035 per call |
| [Snapchat public stories](https://okdata.online/apis/snapchat/users/stories/list/) | `snapchat.list.user_stories` | Post[] | $0.0035 per call · about 50 posts per page |
| [Snapchat story highlights](https://okdata.online/apis/snapchat/users/highlights/list/) | `snapchat.list.user_highlights` | Post[] | $0.0035 per call · about 32 posts per page |
| [Snapchat creator Spotlight videos](https://okdata.online/apis/snapchat/users/videos/list/) | `snapchat.list.user_videos` | Post[] | $0.005 per call · about 20 videos per page |
| [Snapchat Spotlight video](https://okdata.online/apis/snapchat/videos/get/) | `snapchat.get.video` | Post | $0.0035 per call |

## Good for

- Creator discovery: `snapchat.get.user`, `snapchat.list.user_videos`
- Competitor monitoring: `snapchat.get.user`, `snapchat.list.user_stories`, `snapchat.list.user_highlights`
- Content research: `snapchat.list.user_stories`, `snapchat.list.user_highlights`, `snapchat.list.user_videos`, `snapchat.get.video`
