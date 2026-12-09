# Weibo API

> Posts, accounts and the hot search list.

Canonical page: https://okdata.online/apis/weibo/

18 endpoints, $0.002 to $0.044 per call. Region: Mainland China. No Weibo login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Weibo post search](https://okdata.online/apis/weibo/posts/search/) | `weibo.posts.search` | Post[] | $0.002 per call · about 10 posts per page |
| [Weibo hot search](https://okdata.online/apis/weibo/trends/list/) | `weibo.trends.list` | Trend[] | $0.002 per call · about 50 board entries per page |
| [Weibo account profile](https://okdata.online/apis/weibo/users/get/) | `weibo.users.get` | Account | $0.002 per call |
| [Weibo post detail](https://okdata.online/apis/weibo/posts/get/) | `weibo.posts.get` | Post | $0.002 per call |
| [Weibo post comments](https://okdata.online/apis/weibo/posts/comments/list/) | `weibo.posts.comments.list` | Comment[] | $0.002 per call · about 20 comments per page |
| [Weibo comment replies](https://okdata.online/apis/weibo/comments/replies/list/) | `weibo.comments.replies.list` | Comment[] | $0.002 per call · about 20 comments per page |
| [Weibo post likers](https://okdata.online/apis/weibo/posts/likers/list/) | `weibo.posts.likers.list` | Account[] | $0.002 per call · about 50 accounts per page |
| [Weibo account posts](https://okdata.online/apis/weibo/users/posts/list/) | `weibo.users.posts.list` | Post[] | $0.002 per call · about 20 posts per page |
| [Weibo account followers](https://okdata.online/apis/weibo/users/followers/list/) | `weibo.users.followers.list` | Account[] | $0.002 per call · about 20 accounts per page |
| [Weibo account search](https://okdata.online/apis/weibo/users/search/) | `weibo.users.search` | Account[] | $0.002 per call · about 20 accounts per page |
| [Weibo account videos](https://okdata.online/apis/weibo/users/videos/list/) | `weibo.users.videos.list` | Post[] | $0.002 per call · about 20 videos per page |
| [Weibo video transcript](https://okdata.online/apis/weibo/videos/transcript/get/) | `weibo.videos.transcript.get` | Transcript | $0.044 per call |
| [Weibo topic search](https://okdata.online/apis/weibo/topics/search/) | `weibo.topics.search` | Topic[] | $0.002 per call · about 20 results per page |
| [Weibo post reposts](https://okdata.online/apis/weibo/posts/reposts/list/) | `weibo.posts.reposts.list` | Post[] | $0.002 per call · about 20 posts per page |
| [Weibo post search by date](https://okdata.online/apis/weibo/posts/timerange/search/) | `weibo.posts.timerange.search` | Post[] | $0.002 per call · about 10 posts per page |
| [Weibo post video and image files](https://okdata.online/apis/weibo/posts/media/get/) | `weibo.posts.media.get` | PostMedia | $0.002 per call |
| [Weibo category boards](https://okdata.online/apis/weibo/hotspots/list/) | `weibo.hotspots.list` | Trend[] | $0.002 per call · about 50 board entries per page |
| [Weibo AI search answer](https://okdata.online/apis/weibo/ai_answers/get/) | `weibo.ai_answers.get` | Serp | $0.002 per call |

## Good for

- Word of mouth: `weibo.posts.search`, `weibo.posts.comments.list`, `weibo.comments.replies.list`, `weibo.posts.likers.list`, `weibo.posts.reposts.list`, `weibo.posts.timerange.search`, `weibo.ai_answers.get`
- Trend research: `weibo.posts.search`, `weibo.trends.list`, `weibo.topics.search`, `weibo.posts.timerange.search`, `weibo.hotspots.list`, `weibo.ai_answers.get`
- Competitor monitoring: `weibo.users.get`, `weibo.posts.get`, `weibo.users.posts.list`, `weibo.users.followers.list`, `weibo.users.search`, `weibo.users.videos.list`, `weibo.posts.reposts.list`
- Creator discovery: `weibo.users.get`, `weibo.posts.likers.list`, `weibo.users.followers.list`, `weibo.users.search`
- Content research: `weibo.posts.get`, `weibo.users.posts.list`, `weibo.users.videos.list`, `weibo.videos.transcript.get`, `weibo.topics.search`, `weibo.posts.media.get`
- Transcripts: `weibo.videos.transcript.get`
