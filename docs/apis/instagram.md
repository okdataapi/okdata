# Instagram API

> Profiles, posts and reels, comments, hashtags and what a reel says.

Canonical page: https://okdata.online/apis/instagram/

29 endpoints, $0.0025 to $0.022 per call. Region: Global. No Instagram login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Instagram account profile](https://okdata.online/apis/instagram/users/get/) | `instagram.get.user` | Account | $0.005 per call |
| [Instagram account posts](https://okdata.online/apis/instagram/users/posts/list/) | `instagram.list.user_posts` | Post[] | $0.005 per call · about 12 posts per page |
| [Instagram post detail](https://okdata.online/apis/instagram/posts/get/) | `instagram.get.post` | Post | $0.005 per call |
| [Instagram post comments](https://okdata.online/apis/instagram/posts/comments/list/) | `instagram.list.post_comments` | Comment[] | $0.005 per call · about 15 comments per page |
| [Instagram comment replies](https://okdata.online/apis/instagram/comments/replies/list/) | `instagram.list.comment_replies` | Comment[] | $0.005 per call · about 15 comments per page |
| [Instagram hashtag posts](https://okdata.online/apis/instagram/hashtags/posts/list/) | `instagram.list.hashtag_posts` | Post[] | $0.005 per call · about 10 posts per page |
| [Instagram reel transcript](https://okdata.online/apis/instagram/posts/transcript/get/) | `instagram.get.post_transcript` | Transcript | $0.005 per call |
| [Instagram account search](https://okdata.online/apis/instagram/users/search/) | `instagram.search.users` | Account[] | $0.0025 per call · about 20 accounts per page |
| [Instagram post and reel files](https://okdata.online/apis/instagram/posts/media/get/) | `instagram.get.post_media` | PostMedia | $0.005 per call |
| [Instagram Reels search](https://okdata.online/apis/instagram/reels/search/) | `instagram.search.reels` | Post[] | $0.022 per call · about 20 posts per page |
| [Instagram hashtag search](https://okdata.online/apis/instagram/hashtags/search/) | `instagram.hashtags.search` | Topic[] | $0.005 per call · about 55 results per page |
| [Instagram posts at a place](https://okdata.online/apis/instagram/locations/posts/list/) | `instagram.list.location_posts` | Post[] | $0.0025 per call · about 12 posts per page |
| [Instagram place detail](https://okdata.online/apis/instagram/locations/get/) | `instagram.get.location` | Place | $0.0025 per call |
| [Instagram related accounts](https://okdata.online/apis/instagram/users/related/) | `instagram.related.users` | Account[] | $0.005 per call · about 80 accounts per page |
| [Instagram account stories](https://okdata.online/apis/instagram/users/stories/list/) | `instagram.list.user_stories` | Post[] | $0.005 per call · about 10 posts per page |
| [Instagram posts tagging an account](https://okdata.online/apis/instagram/users/tagged_posts/list/) | `instagram.list.user_tagged_posts` | Post[] | $0.005 per call · about 20 posts per page |
| [Instagram Reels using a track](https://okdata.online/apis/instagram/music/reels/list/) | `instagram.list.audio_reels` | Post[] | $0.0025 per call · about 12 posts per page |
| [Instagram recommended Reels](https://okdata.online/apis/instagram/reels/recommended/list/) | `instagram.list.recommended_reels` | Post[] | $0.0025 per call · about 10 posts per page |
| [Instagram account reposts](https://okdata.online/apis/instagram/users/reposts/list/) | `instagram.list.user_reposts` | Post[] | $0.0025 per call · about 12 posts per page |
| [Instagram story highlights](https://okdata.online/apis/instagram/users/highlights/list/) | `instagram.list.user_highlights` | ChannelsCollection[] | $0.0035 per call · about 10 results per page |
| [Instagram stories in a highlight](https://okdata.online/apis/instagram/highlights/stories/list/) | `instagram.list.highlight_stories` | Post[] | $0.0025 per call · about 10 posts per page |
| [Instagram cities in a country](https://okdata.online/apis/instagram/cities/list/) | `instagram.list.cities` | Place[] | $0.0025 per call · about 96 results per page |
| [Instagram places in a city](https://okdata.online/apis/instagram/cities/locations/list/) | `instagram.list.city_locations` | Place[] | $0.0025 per call · about 96 results per page |
| [Instagram places nearby](https://okdata.online/apis/instagram/locations/related/) | `instagram.related.locations` | Place[] | $0.0025 per call · about 20 results per page |
| [Instagram place search](https://okdata.online/apis/instagram/locations/search/) | `instagram.search.locations` | Place[] | $0.005 per call · about 30 results per page |
| [Instagram music search](https://okdata.online/apis/instagram/music/search/) | `instagram.search.music` | Music[] | $0.005 per call · about 10 results per page |
| [Instagram Explore posts](https://okdata.online/apis/instagram/explore/posts/list/) | `instagram.list.explore_posts` | Post[] | $0.0025 per call · about 12 posts per page |
| [Instagram account engagement](https://okdata.online/apis/instagram/users/metrics/) | `instagram.metrics.user` | Account | $0.0025 per call |
| [Instagram post search](https://okdata.online/apis/instagram/posts/search/) | `instagram.search.posts` | Post[] | $0.022 per call · about 20 posts per page |

## Good for

- Creator discovery: `instagram.get.user`, `instagram.search.users`, `instagram.search.reels`, `instagram.related.users`, `instagram.list.user_tagged_posts`, `instagram.metrics.user`, `instagram.search.posts`
- Competitor monitoring: `instagram.get.user`, `instagram.list.user_posts`, `instagram.get.post`, `instagram.search.users`, `instagram.list.location_posts`, `instagram.related.users`, `instagram.list.user_stories`, `instagram.list.user_reposts`, `instagram.list.user_highlights`, `instagram.metrics.user`
- Content research: `instagram.list.user_posts`, `instagram.get.post`, `instagram.list.hashtag_posts`, `instagram.get.post_transcript`, `instagram.get.post_media`, `instagram.search.reels`, `instagram.hashtags.search`, `instagram.list.user_stories`, `instagram.list.audio_reels`, `instagram.list.recommended_reels`, `instagram.list.user_reposts`, `instagram.list.user_highlights`, `instagram.list.highlight_stories`, `instagram.list.cities`, `instagram.list.city_locations`, `instagram.related.locations`, `instagram.search.locations`, `instagram.search.music`, `instagram.list.explore_posts`, `instagram.search.posts`
- Word of mouth: `instagram.list.post_comments`, `instagram.list.comment_replies`, `instagram.list.location_posts`, `instagram.get.location`, `instagram.list.user_tagged_posts`
- Trend research: `instagram.list.hashtag_posts`, `instagram.hashtags.search`, `instagram.list.audio_reels`, `instagram.list.recommended_reels`, `instagram.search.music`, `instagram.list.explore_posts`
- Transcripts: `instagram.get.post_transcript`
