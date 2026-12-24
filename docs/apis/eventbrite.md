# Eventbrite API

> The ticketing site for live events: the popular organizers in a city, an organizer's page with how many events it has hosted and its followers, and its events with dates, venues and ticket status.

Canonical page: https://okdata.online/apis/eventbrite/

3 endpoints, $0.0035 to $0.035 per call. Region: Global. No Eventbrite login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Popular Eventbrite organizers in a city](https://okdata.online/apis/eventbrite/organizers/trending/) | `eventbrite.trending.organizers` | Account[] | $0.035 per call · about 8 accounts per page |
| [Eventbrite organizer profile](https://okdata.online/apis/eventbrite/organizers/get/) | `eventbrite.get.organizer` | Account | $0.005 per call |
| [An Eventbrite organizer's events](https://okdata.online/apis/eventbrite/organizers/events/list/) | `eventbrite.list.organizer_events` | Event[] | $0.0035 per call · about 50 results per page |

## Good for

- Competitor monitoring: `eventbrite.trending.organizers`, `eventbrite.get.organizer`, `eventbrite.list.organizer_events`
- Creator discovery: `eventbrite.trending.organizers`
- Content research: `eventbrite.list.organizer_events`
