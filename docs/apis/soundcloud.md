# SoundCloud API

> Music and audio from independent artists: track search and details with plays, likes and reposts, and artist profiles.

Canonical page: https://okdata.online/apis/soundcloud/

4 endpoints, $0.0035 per call. Region: Global. No SoundCloud login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [SoundCloud track search](https://okdata.online/apis/soundcloud/tracks/search/) | `soundcloud.tracks.search` | Music[] | $0.0035 per call · about 20 results per page |
| [SoundCloud track details](https://okdata.online/apis/soundcloud/tracks/get/) | `soundcloud.tracks.get` | Music | $0.0035 per call |
| [SoundCloud artist profile](https://okdata.online/apis/soundcloud/users/get/) | `soundcloud.users.get` | Account | $0.0035 per call |
| [SoundCloud playlist search](https://okdata.online/apis/soundcloud/playlists/search/) | `soundcloud.search.playlists` | Music[] | $0.0035 per call · about 20 results per page |

## Good for

- Trend research: `soundcloud.tracks.search`
- Content research: `soundcloud.tracks.search`, `soundcloud.tracks.get`, `soundcloud.search.playlists`
- Competitor monitoring: `soundcloud.tracks.get`, `soundcloud.users.get`
- Creator discovery: `soundcloud.users.get`, `soundcloud.search.playlists`
