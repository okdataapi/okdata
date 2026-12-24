# Flickr API

> The photo-sharing community of photographers worldwide: photo search, a photo with its views, faves, tags and license, an account's public photos, the newest photos with a tag, and a group's photo pool and discussions.

Canonical page: https://okdata.online/apis/flickr/

6 endpoints, $0.005 to $0.035 per call. Region: Global. No Flickr login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Flickr photo search](https://okdata.online/apis/flickr/photos/search/) | `flickr.search.photos` | Post[] | $0.005 per call · about 25 posts per page |
| [Flickr photo detail](https://okdata.online/apis/flickr/photos/get/) | `flickr.get.photo` | Post | $0.005 per call |
| [Flickr account photos](https://okdata.online/apis/flickr/users/photos/list/) | `flickr.list.user_photos` | Post[] | $0.005 per call · about 25 posts per page |
| [Flickr photos by tag](https://okdata.online/apis/flickr/tags/photos/list/) | `flickr.list.tag_photos` | Post[] | $0.022 per call · about 20 posts per page |
| [A Flickr group's photo pool](https://okdata.online/apis/flickr/groups/photos/list/) | `flickr.list.group_photos` | Post[] | $0.022 per call · about 20 posts per page |
| [A Flickr group's discussions](https://okdata.online/apis/flickr/groups/discussions/list/) | `flickr.list.group_discussions` | Post[] | $0.035 per call · about 20 posts per page |

## Good for

- Content research: `flickr.search.photos`, `flickr.get.photo`, `flickr.list.user_photos`, `flickr.list.tag_photos`, `flickr.list.group_photos`, `flickr.list.group_discussions`
- Trend research: `flickr.search.photos`, `flickr.list.tag_photos`
- Competitor monitoring: `flickr.list.user_photos`
- Word of mouth: `flickr.list.group_discussions`
