# Backlink

> One link to a site or page from another page: the page it is on, the page it points to, its text, whether search engines follow it, when it was first and last seen, and authority estimates.

Canonical page: https://okdata.online/docs/objects/backlink/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `source_url` | string | The page the link is on. |
| `source_domain` | string \| null | That page's domain. |
| `source_title` | string \| null | That page's title. |
| `target_url` | string \| null | The page it links to, on the site asked about. |
| `anchor` | string \| null | The link text; for an image link, its alt text; null when there is none. |
| `type` | string \| null | anchor (a text link), image, redirect, canonical or alternate. |
| `dofollow` | boolean \| null | Whether search engines follow it: true unless the link is marked nofollow. |
| `first_seen` | string \| null | When the link was first seen (ISO). |
| `last_seen` | string \| null | When it was last seen (ISO). |
| `lost` | boolean \| null | Gone at the last check. |
| `rank` | integer \| null | The link's authority estimate, 0 to 100. |
| `domain_rank` | integer \| null | The linking domain's authority estimate, 0 to 100. |
| `spam_score` | integer \| null | How spammy the link looks, 0 to 100 (an estimate). |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a Backlink

- [Backlinks of a site](https://okdata.online/apis/seo/backlinks/list/) (`seo.list.backlinks`): $0.095 per call · about 100 results per page
