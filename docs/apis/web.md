# Web pages API

> Any public web page by its link, read fresh: its text as clean Markdown for AI models and search indexes, or the HTML the site serves.

Canonical page: https://okdata.online/apis/web/

4 endpoints, $0.005 per call. Region: Global. No Web pages login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Web page as Markdown](https://okdata.online/apis/web/pages/markdown/get/) | `web.get.page_markdown` | Post | $0.005 per call |
| [Web page HTML](https://okdata.online/apis/web/pages/html/get/) | `web.get.page_html` | Post | $0.005 per call |
| [Several web pages as Markdown](https://okdata.online/apis/web/pages/list/) | `web.list.pages` | Post[] | $0.005 per call · about 20 posts per page |
| [Website crawl as Markdown](https://okdata.online/apis/web/sites/pages/list/) | `web.list.site_pages` | Post[] | $0.005 per call · about 10 posts per page |

## Good for

- Content research: `web.get.page_markdown`, `web.get.page_html`, `web.list.pages`, `web.list.site_pages`
