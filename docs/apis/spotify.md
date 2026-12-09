# Spotify API

> The world's largest music streaming service: song search, song details with total plays, and artist profiles with monthly listeners and top songs.

Canonical page: https://okdata.online/apis/spotify/

3 endpoints, $0.003 per call. Region: Global. No Spotify login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Spotify track search](https://okdata.online/apis/spotify/tracks/search/) | `spotify.tracks.search` | Music[] | $0.003 per call · about 20 results per page |
| [Spotify track details](https://okdata.online/apis/spotify/tracks/get/) | `spotify.tracks.get` | Music | $0.003 per call |
| [Spotify artist profile](https://okdata.online/apis/spotify/artists/get/) | `spotify.artists.get` | Account | $0.003 per call |

## Good for

- Trend research: `spotify.tracks.search`
- Content research: `spotify.tracks.search`, `spotify.tracks.get`
- Competitor monitoring: `spotify.tracks.get`, `spotify.artists.get`
- Creator discovery: `spotify.artists.get`
