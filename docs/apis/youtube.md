# YouTube API

> Videos, comments and transcripts, trending Shorts, hashtag pages and the search inside a channel, the games most watched live and their streams, and YouTube Music charts and new releases.

Canonical page: https://okdata.online/apis/youtube/

26 endpoints, $0.0025 to $0.06 per call. Region: Global. No YouTube login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [YouTube video search](https://okdata.online/apis/youtube/videos/search/) | `youtube.search.videos` | Post[] | $0.005 per call · about 20 videos per page |
| [YouTube video detail](https://okdata.online/apis/youtube/videos/get/) | `youtube.get.video` | Post | $0.005 per call |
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
| [YouTube top games](https://okdata.online/apis/youtube/games/trending/) | `youtube.trending.games` | Trend[] | $0.06 per call · about 50 board entries per page |
| [A YouTube game's live streams](https://okdata.online/apis/youtube/games/lives/list/) | `youtube.list.game_lives` | LiveRoom[] | $0.06 per call · about 50 results per page |
| [YouTube Music charts](https://okdata.online/apis/youtube/music/charts/list/) | `youtube.list.music_charts` | ChannelsCollection[] | $0.06 per call · about 20 results per page |
| [YouTube Music new releases](https://okdata.online/apis/youtube/music/releases/list/) | `youtube.list.music_releases` | Music[] | $0.06 per call · about 50 results per page |
| [YouTube hashtag videos](https://okdata.online/apis/youtube/hashtags/videos/list/) | `youtube.list.hashtag_videos` | Post[] | $0.0025 per call · about 36 videos per page |
| [Search inside a YouTube channel](https://okdata.online/apis/youtube/channels/videos/search/) | `youtube.search.channel_videos` | Post[] | $0.0025 per call · about 30 videos per page |
| [YouTube trending Shorts](https://okdata.online/apis/youtube/shorts/trending/) | `youtube.trending.shorts` | Post[] | $0.005 per call · about 35 posts per page |

## Good for

- Content research: `youtube.search.videos`, `youtube.get.video_transcript`, `youtube.list.channel_posts`, `youtube.get.post`, `youtube.list.channel_videos`, `youtube.shorts.search`, `youtube.channels.playlists.list`, `youtube.playlists.videos.list`, `youtube.videos.related.list`, `youtube.suggestions.list`, `youtube.list.channel_lives`, `youtube.list.recommended_shorts`, `youtube.list.music_charts`, `youtube.list.music_releases`, `youtube.list.hashtag_videos`, `youtube.search.channel_videos`, `youtube.trending.shorts`
- Competitor monitoring: `youtube.get.video`, `youtube.list.channel_posts`, `youtube.get.post`, `youtube.get.channel`, `youtube.search.channels`, `youtube.list.channel_videos`, `youtube.channels.playlists.list`, `youtube.videos.related.list`, `youtube.list.channel_lives`, `youtube.search.channel_videos`
- Word of mouth: `youtube.list.video_comments`, `youtube.list.comment_replies`, `youtube.list.post_comments`, `youtube.list.post_comment_replies`
- Transcripts: `youtube.get.video_transcript`
- Creator discovery: `youtube.get.channel`, `youtube.search.channels`, `youtube.list.game_lives`
- Trend research: `youtube.shorts.search`, `youtube.suggestions.list`, `youtube.list.recommended_shorts`, `youtube.trending.games`, `youtube.list.game_lives`, `youtube.list.music_charts`, `youtube.list.music_releases`, `youtube.list.hashtag_videos`, `youtube.trending.shorts`
