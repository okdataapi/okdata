# Spotify API

> The world's largest music streaming service: song search, song details with total plays, and artist profiles with monthly listeners and top songs.

Canonical page: https://okdata.online/apis/spotify/

8 endpoints, $0.0025 to $0.0035 per call. Region: Global. No Spotify login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Spotify track search](https://okdata.online/apis/spotify/tracks/search/) | `spotify.tracks.search` | Music[] | $0.0035 per call · about 20 results per page |
| [Spotify track details](https://okdata.online/apis/spotify/tracks/get/) | `spotify.tracks.get` | Music | $0.0035 per call |
| [Spotify song lyrics](https://okdata.online/apis/spotify/tracks/lyrics/get/) | `spotify.get.track_lyrics` | Transcript | $0.0025 per call |
| [Spotify artist profile](https://okdata.online/apis/spotify/artists/get/) | `spotify.artists.get` | Account | $0.0035 per call |
| [Spotify artist albums](https://okdata.online/apis/spotify/artists/albums/list/) | `spotify.list.artist_albums` | Music[] | $0.0035 per call · about 50 results per page |
| [Spotify podcast show](https://okdata.online/apis/spotify/shows/get/) | `spotify.get.show` | Account | $0.0025 per call |
| [Spotify podcast episodes](https://okdata.online/apis/spotify/shows/episodes/list/) | `spotify.list.show_episodes` | Post[] | $0.0025 per call · about 50 posts per page |
| [Spotify album](https://okdata.online/apis/spotify/albums/get/) | `spotify.get.album` | Music | $0.0035 per call |

## Good for

- Trend research: `spotify.tracks.search`
- Content research: `spotify.tracks.search`, `spotify.tracks.get`, `spotify.get.track_lyrics`, `spotify.list.artist_albums`, `spotify.list.show_episodes`, `spotify.get.album`
- Competitor monitoring: `spotify.tracks.get`, `spotify.artists.get`, `spotify.list.artist_albums`, `spotify.get.show`, `spotify.list.show_episodes`
- Creator discovery: `spotify.artists.get`, `spotify.get.show`
