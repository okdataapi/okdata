# Flickr API

> The photo-sharing community of photographers worldwide: photo search, a photo with its views, faves, tags and license, and an account's public photos.

Canonical page: https://okdata.online/apis/flickr/

3 endpoints, $0.005 per call. Region: Global. No Flickr login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Flickr photo search](https://okdata.online/apis/flickr/photos/search/) | `flickr.search.photos` | Post[] | $0.005 per call · about 25 posts per page |
| [Flickr photo detail](https://okdata.online/apis/flickr/photos/get/) | `flickr.get.photo` | Post | $0.005 per call |
| [Flickr account photos](https://okdata.online/apis/flickr/users/photos/list/) | `flickr.list.user_photos` | Post[] | $0.005 per call · about 25 posts per page |

## Good for

- Content research: `flickr.search.photos`, `flickr.get.photo`, `flickr.list.user_photos`
- Trend research: `flickr.search.photos`
- Competitor monitoring: `flickr.list.user_photos`
