# Event

> A public event on a social platform: when and where it happens, who hosts it, how many people responded and its cover picture.

Canonical page: https://okdata.online/docs/objects/event/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | The event ID; facebook.get.event takes it. |
| `url` | string | The event page. |
| `name` | string | The event's name. |
| `description` | string \| null | What the host wrote about it; null in lists that do not carry it. |
| `starts_at` | string \| null | When it starts, ISO 8601 in UTC; null where the platform gives only a date (ext.start_date). |
| `ends_at` | string \| null | When it ends, ISO 8601 in UTC, where the event lists an end. |
| `place_name` | string \| null | Where it happens, as the platform names the venue. |
| `address` | string \| null | The venue's address, where given. |
| `city` | string \| null | The venue's city, where given. |
| `online` | boolean \| null | Whether it happens online. |
| `canceled` | boolean \| null | Whether the host canceled it. |
| `host` | AccountRef \| null | Who hosts it: the first host the event names. |
| `going` | integer \| null | People going, where shown. |
| `interested` | integer \| null | People interested, where shown. |
| `responded` | integer \| null | Going and interested together, as the event page counts them. |
| `image_url` | string \| null | The event's cover picture. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### AccountRef

| Field | Type | Description |
|---|---|---|
| `id` | string | Account ID on the platform. |
| `username` | string \| null | Handle, where the platform has one. |
| `name` | string \| null | Display name. |
| `avatar_url` | string \| null | Avatar image URL. |
| `followers` | integer \| null | Follower count at fetch time. |
| `verified` | boolean \| null | Whether the platform shows a verification badge. |

## Endpoints that return a Event

- [Facebook event](https://okdata.online/apis/facebook/events/get/) (`facebook.get.event`): $0.0025 per call
- [Facebook event search](https://okdata.online/apis/facebook/events/search/) (`facebook.search.events`): $0.0025 per call · about 10 results per page
- [Facebook Page events](https://okdata.online/apis/facebook/pages/events/list/) (`facebook.list.page_events`): $0.0025 per call · about 8 results per page
- [Douyin creator campaigns](https://okdata.online/apis/douyin/creator/campaigns/list/) (`douyin.list.creator_campaigns`): $0.0025 per call · about 15 results per page
- [Douyin creator campaign](https://okdata.online/apis/douyin/creator/campaigns/get/) (`douyin.get.creator_campaign`): $0.0025 per call
- [Douyin hot-spot calendar](https://okdata.online/apis/douyin/hot_calendar/list/) (`douyin.list.hot_calendar`): $0.0025 per call · about 20 results per page
- [Douyin hot-spot calendar event](https://okdata.online/apis/douyin/hot_calendar/get/) (`douyin.get.hot_calendar_event`): $0.0025 per call
- [An Eventbrite organizer's events](https://okdata.online/apis/eventbrite/organizers/events/list/) (`eventbrite.list.organizer_events`): $0.0035 per call · about 50 results per page
- [Bilibili's ticketed events](https://okdata.online/apis/bilibili/events/list/) (`bilibili.list.events`): $0.028 per call · about 16 results per page
- [Bilibili event and its tickets](https://okdata.online/apis/bilibili/events/get/) (`bilibili.get.event`): $0.0025 per call
