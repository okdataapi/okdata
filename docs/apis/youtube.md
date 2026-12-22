# YouTube API

> Videos, comments and transcripts.

Canonical page: https://okdata.online/apis/youtube/

19 endpoints, $0.0025 to $0.005 per call. Region: Global. No YouTube login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [YouTube video search](https://okdata.online/apis/youtube/videos/search/) | `youtube.search.videos` | Post[] | $0.005 per call · about 20 videos per page |
| [YouTube video detail](https://okdata.online/apis/youtube/videos/get/) | `youtube.get.video` | Post | $0.0025 per call |
| [YouTube video comments](https://okdata.online/apis/youtube/videos/comments/list/) | `youtube.list.video_comments` | Comment[] | $0.0025 per call · about 20 comments per page |
| [YouTube video transcript](https://okdata.online/apis/youtube/videos/transcript/get/) | `youtube.get.video_transcript` | Transcript | $0.005 per call |
| [YouTube comment replies](https://okdata.online/apis/youtube/comments/replies/list/) | `youtube.list.comment_replies` | Comment[] | $0.0025 per call · about 10 comments per page |
| [YouTube channel posts](https://okdata.online/apis/youtube/channels/posts/list/) | `youtube.list.channel_posts` | Post[] | $0.005 per call · about 10 posts per page |
| [YouTube post detail](https://okdata.online/apis/youtube/posts/get/) | `youtube.get.post` | Post | $0.0025 per call |
| [YouTube channel profile](https://okdata.online/apis/youtube/channels/get/) | `youtube.get.channel` | Account | $0.005 per call |
| [YouTube channel search](https://okdata.online/apis/youtube/channels/search/) | `youtube.search.channels` | Account[] | $0.005 per call · about 20 accounts per page |
| [YouTube channel videos](https://okdata.online/apis/youtube/channels/videos/list/) | `youtube.list.channel_videos` | Post[] | $0.0025 per call · about 30 videos per page |
| [YouTube Shorts search](https://okdata.online/apis/youtube/shorts/search/) | `youtube.shorts.search` | Post[] | $0.0025 per call · about 50 posts per page |
| [YouTube channel playlists](https://okdata.online/apis/youtube/channels/playlists/list/) | `youtube.channels.playlists.list` | ChannelsCollection[] | $0.0025 per call · about 30 results per page |
| [YouTube playlist videos](https://okdata.online/apis/youtube/playlists/videos/list/) | `youtube.playlists.videos.list` | Post[] | $0.0025 per call · about 100 videos per page |
| [YouTube related videos](https://okdata.online/apis/youtube/videos/related/list/) | `youtube.videos.related.list` | Post[] | $0.0025 per call · about 20 posts per page |
| [YouTube search suggestions](https://okdata.online/apis/youtube/suggestions/list/) | `youtube.suggestions.list` | Trend[] | $0.0025 per call · about 14 board entries per page |
| [YouTube channel live streams](https://okdata.online/apis/youtube/channels/lives/list/) | `youtube.list.channel_lives` | Post[] | $0.0025 per call · about 30 posts per page |
| [YouTube channel post comments](https://okdata.online/apis/youtube/posts/comments/list/) | `youtube.list.post_comments` | Comment[] | $0.0025 per call · about 20 comments per page |
| [YouTube channel post comment replies](https://okdata.online/apis/youtube/posts/comments/replies/list/) | `youtube.list.post_comment_replies` | Comment[] | $0.0025 per call · about 10 comments per page |
| [YouTube recommended Shorts](https://okdata.online/apis/youtube/shorts/recommended/list/) | `youtube.list.recommended_shorts` | Post[] | $0.0025 per call · about 10 posts per page |

## Good for

- Content research: `youtube.search.videos`, `youtube.get.video_transcript`, `youtube.list.channel_posts`, `youtube.get.post`, `youtube.list.channel_videos`, `youtube.shorts.search`, `youtube.channels.playlists.list`, `youtube.playlists.videos.list`, `youtube.videos.related.list`, `youtube.suggestions.list`, `youtube.list.channel_lives`, `youtube.list.recommended_shorts`
- Competitor monitoring: `youtube.get.video`, `youtube.list.channel_posts`, `youtube.get.post`, `youtube.get.channel`, `youtube.search.channels`, `youtube.list.channel_videos`, `youtube.channels.playlists.list`, `youtube.videos.related.list`, `youtube.list.channel_lives`
- Word of mouth: `youtube.list.video_comments`, `youtube.list.comment_replies`, `youtube.list.post_comments`, `youtube.list.post_comment_replies`
- Transcripts: `youtube.get.video_transcript`
- Creator discovery: `youtube.get.channel`, `youtube.search.channels`
- Trend research: `youtube.shorts.search`, `youtube.suggestions.list`, `youtube.list.recommended_shorts`
