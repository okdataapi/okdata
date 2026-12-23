# LinkProfile

> Backlink figures for a site or page, one of its pages, a domain linking to it, an anchor text, a competing domain or a month: backlinks, linking domains and pages, and authority and spam estimates.

Canonical page: https://okdata.online/docs/objects/link_profile/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `target` | string | What the figures are for: the site or page asked about, one of its pages, a domain linking to it, an anchor text ('' for links without text) or a competing domain. |
| `date` | string \| null | In a month-by-month history, the month's last day (YYYY-MM-DD); null otherwise. |
| `backlinks` | integer \| null | Links pointing at it. |
| `referring_domains` | integer \| null | Domains linking to it. |
| `referring_pages` | integer \| null | Pages linking to it. |
| `broken_backlinks` | integer \| null | Links that point at pages that no longer answer. |
| `rank` | integer \| null | Authority estimate, 0 to 100. |
| `spam_score` | integer \| null | How spammy the links look, 0 to 100 (an estimate). |
| `first_seen` | string \| null | When a link to it was first seen (ISO). |
| `lost_at` | string \| null | When its links were last seen, if they are all gone (ISO); null while any is live. |
| `new_backlinks` | integer \| null | In a history: links found that month; null otherwise. |
| `lost_backlinks` | integer \| null | In a history: links lost that month; null otherwise. |
| `new_referring_domains` | integer \| null | In a history: linking domains gained that month; null otherwise. |
| `lost_referring_domains` | integer \| null | In a history: linking domains lost that month; null otherwise. |
| `shared_referring_domains` | integer \| null | For a competing domain: linking domains it shares with the site asked about; null otherwise. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a LinkProfile

- [Backlink summary of a site](https://okdata.online/apis/seo/backlinks/summary/get/) (`seo.get.backlink_summary`): $0.095 per call
- [Backlink history by month](https://okdata.online/apis/seo/backlinks/history/) (`seo.history.backlinks`): $0.12 per call · about 100 results per page
- [Domains linking to a site](https://okdata.online/apis/seo/backlinks/referring_domains/list/) (`seo.list.referring_domains`): $0.095 per call · about 100 results per page
- [Anchor texts of links to a site](https://okdata.online/apis/seo/backlinks/anchors/list/) (`seo.list.backlink_anchors`): $0.095 per call · about 100 results per page
- [Most-linked pages of a site](https://okdata.online/apis/seo/backlinks/pages/list/) (`seo.list.top_linked_pages`): $0.095 per call · about 100 results per page
- [Backlink competitors of a site](https://okdata.online/apis/seo/backlinks/competitors/list/) (`seo.list.backlink_competitors`): $0.095 per call · about 100 results per page
- [Backlink counts of many sites](https://okdata.online/apis/seo/backlinks/counts/list/) (`seo.list.backlink_counts`): $0.24 per call · about 1000 results per page
