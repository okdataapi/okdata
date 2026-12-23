# TrafficRestriction

> A plate-number traffic restriction in a Chinese city on a day: whether it applies, the plate end digits kept off the roads, the hours, the zone and the rule in full.

Canonical page: https://okdata.online/docs/objects/traffic_restriction/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `city` | string | The city, as the source names it. |
| `city_code` | string | The city's 6-digit administrative code. |
| `date` | string | The day, YYYY-MM-DD in China time. |
| `weekday` | string \| null | The weekday, in Chinese (星期二). |
| `vehicle_type` | string \| null | Which vehicles the rule is for, in the city's words (通用 for all). |
| `restricted` | boolean \| null | Whether plate-number restrictions apply that day; false when the city says 不限行. |
| `plates` | string \| null | The plate end digits kept off the roads that day, as the city puts it (1和6); null when nothing is restricted. |
| `plate_rule` | string \| null | Which character of the plate counts, in the city's words. |
| `hours` | string[] \| null | When the restriction applies, as the city gives the hours (07:00-20:00), with the city's label in front where it gives one. |
| `zone` | string \| null | Where it applies, in the city's words. |
| `rule` | string \| null | The rule in full, in the city's words. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a TrafficRestriction

- [Plate-number traffic restrictions in a Chinese city](https://okdata.online/apis/all/traffic_restrictions/list/) (`all.list.traffic_restrictions`): $0.007 per call · about 10 results per page
