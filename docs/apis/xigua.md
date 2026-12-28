# Xigua Video API

> Longer videos from China: search, video stats, comments, creators and their uploads.

Canonical page: https://okdata.online/apis/xigua/

7 endpoints, $0.0025 to $0.06 per call. Region: Mainland China. No Xigua Video login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Xigua Video search](https://okdata.online/apis/xigua/videos/search/) | `xigua.videos.search` | Post[] | $0.0025 per call · about 10 videos per page |
| [Xigua Video detail](https://okdata.online/apis/xigua/videos/get/) | `xigua.videos.get` | Post | $0.005 per call |
| [Xigua Video comments](https://okdata.online/apis/xigua/videos/comments/list/) | `xigua.videos.comments.list` | Comment[] | $0.0025 per call · about 20 comments per page |
| [Xigua Video creator profile](https://okdata.online/apis/xigua/users/get/) | `xigua.users.get` | Account | $0.0025 per call |
| [Xigua Video creator videos](https://okdata.online/apis/xigua/users/videos/list/) | `xigua.users.videos.list` | Post[] | $0.0025 per call · about 30 videos per page |
| [Xigua video transcript](https://okdata.online/apis/xigua/videos/transcript/get/) | `xigua.videos.transcript.get` | Transcript | $0.06 per call |
| [Xigua Video files](https://okdata.online/apis/xigua/videos/media/get/) | `xigua.get.video_media` | PostMedia | $0.0025 per call |

## Good for

- Content research: `xigua.videos.search`, `xigua.videos.get`, `xigua.users.videos.list`, `xigua.videos.transcript.get`, `xigua.get.video_media`
- Competitor monitoring: `xigua.videos.search`, `xigua.videos.get`, `xigua.users.get`, `xigua.users.videos.list`
- Word of mouth: `xigua.videos.comments.list`
- Creator discovery: `xigua.users.get`
- Transcripts: `xigua.videos.transcript.get`
