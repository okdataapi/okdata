# Pinterest API

> Visual ideas people save: pin search, a pin with its saves and the link it points to, and the pins on a board.

Canonical page: https://okdata.online/apis/pinterest/

40 endpoints, $0.0025 to $0.095 per call. Region: Global. No Pinterest login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Pinterest pin search](https://okdata.online/apis/pinterest/pins/search/) | `pinterest.search.pins` | Post[] | $0.005 per call · about 20 posts per page |
| [Pinterest pin detail](https://okdata.online/apis/pinterest/pins/get/) | `pinterest.get.pin` | Post | $0.005 per call |
| [Pinterest board pins](https://okdata.online/apis/pinterest/boards/pins/list/) | `pinterest.boards.pins.list` | Post[] | $0.005 per call · about 16 posts per page |
| [Pinterest account pins](https://okdata.online/apis/pinterest/users/pins/list/) | `pinterest.list.user_pins` | Post[] | $0.005 per call · about 15 posts per page |
| [Pinterest account Idea Pins](https://okdata.online/apis/pinterest/users/idea_pins/list/) | `pinterest.list.user_idea_pins` | Post[] | $0.06 per call · about 15 posts per page |
| [Pinterest search within an account](https://okdata.online/apis/pinterest/users/pins/search/) | `pinterest.search.user_pins` | Post[] | $0.06 per call · about 25 posts per page |
| [Pinterest related pins](https://okdata.online/apis/pinterest/pins/related/) | `pinterest.related.pins` | Post[] | $0.005 per call · about 12 posts per page |
| [Pinterest board ideas](https://okdata.online/apis/pinterest/boards/pins/related/) | `pinterest.related.board_pins` | Post[] | $0.045 per call · about 25 posts per page |
| [Pinterest search by image](https://okdata.online/apis/pinterest/pins/search_by_image/) | `pinterest.search.pins_by_image` | Post[] | $0.06 per call · about 25 posts per page |
| [Pinterest pin search guides](https://okdata.online/apis/pinterest/pins/keywords/list/) | `pinterest.list.pin_keywords` | KeywordRelated[] | $0.06 per call · about 20 results per page |
| [Pinterest trending keywords](https://okdata.online/apis/pinterest/keywords/trending/) | `pinterest.trending.keywords` | Trend[] | $0.095 per call · about 50 board entries per page |
| [Pinterest product categories](https://okdata.online/apis/pinterest/product_categories/list/) | `pinterest.list.product_categories` | ProductCategory[] | $0.0025 per call · about 400 results per page |
| [Pinterest product category trend](https://okdata.online/apis/pinterest/product_categories/history/) | `pinterest.history.product_category` | KeywordHistory | $0.007 per call |
| [Pinterest Today](https://okdata.online/apis/pinterest/today/articles/list/) | `pinterest.list.today_articles` | Topic[] | $0.06 per call · about 10 articles per page |
| [Pinterest featured boards](https://okdata.online/apis/pinterest/boards/featured/list/) | `pinterest.list.featured_boards` | Topic[] | $0.06 per call · about 10 results per page |
| [Pinterest merchant status](https://okdata.online/apis/pinterest/merchants/get/) | `pinterest.get.merchant` | Shop | $0.012 per call |
| [Pinterest interest search](https://okdata.online/apis/pinterest/interests/search/) | `pinterest.search.interests` | Topic[] | $0.06 per call · about 25 results per page |
| [Pinterest shopping search](https://okdata.online/apis/pinterest/products/search/) | `pinterest.search.products` | Product[] | $0.06 per call · about 15 products per page |
| [Pinterest board](https://okdata.online/apis/pinterest/boards/get/) | `pinterest.get.board` | Topic | $0.0035 per call |
| [Pinterest board search](https://okdata.online/apis/pinterest/boards/search/) | `pinterest.search.boards` | Topic[] | $0.06 per call · about 50 results per page |
| [Pinterest account's boards](https://okdata.online/apis/pinterest/users/boards/list/) | `pinterest.list.user_boards` | Topic[] | $0.0035 per call · about 20 results per page |
| [Newest pins on a Pinterest board](https://okdata.online/apis/pinterest/boards/pins/newest/list/) | `pinterest.list.board_newest_pins` | Post[] | $0.0035 per call · about 50 posts per page |
| [Pinterest board sections](https://okdata.online/apis/pinterest/boards/sections/list/) | `pinterest.list.board_sections` | Topic[] | $0.095 per call · about 25 results per page |
| [Pins in a board section](https://okdata.online/apis/pinterest/boards/sections/pins/list/) | `pinterest.list.section_pins` | Post[] | $0.035 per call · about 25 posts per page |
| [Pinterest pin comments](https://okdata.online/apis/pinterest/pins/comments/list/) | `pinterest.list.pin_comments` | Comment[] | $0.035 per call · about 20 comments per page |
| [Pinterest comment replies](https://okdata.online/apis/pinterest/comments/replies/list/) | `pinterest.list.comment_replies` | Comment[] | $0.075 per call · about 20 comments per page |
| [Pinterest search suggestions](https://okdata.online/apis/pinterest/keywords/related/) | `pinterest.related.keywords` | KeywordRelated[] | $0.005 per call · about 12 results per page |
| [Pinterest search refinements](https://okdata.online/apis/pinterest/keywords/refinements/list/) | `pinterest.list.keyword_refinements` | KeywordRelated[] | $0.0035 per call · about 40 results per page |
| [Pinterest keyword audience](https://okdata.online/apis/pinterest/keywords/audience/get/) | `pinterest.get.keyword_audience` | KeywordAudience | $0.035 per call |
| [Pinterest related searches' trend](https://okdata.online/apis/pinterest/keywords/related/history/) | `pinterest.history.related_keywords` | KeywordHistory[] | $0.0025 per call · about 5 results per page |
| [Pinterest holidays and seasons](https://okdata.online/apis/pinterest/seasonal_moments/list/) | `pinterest.list.seasonal_moments` | Topic[] | $0.0025 per call · about 20 results per page |
| [Pinterest interests](https://okdata.online/apis/pinterest/interests/list/) | `pinterest.list.interests` | Topic[] | $0.0025 per call · about 20 results per page |
| [Pinterest interest](https://okdata.online/apis/pinterest/interests/get/) | `pinterest.get.interest` | Topic | $0.0025 per call |
| [Pinterest interest pins](https://okdata.online/apis/pinterest/interests/pins/list/) | `pinterest.list.interest_pins` | Post[] | $0.06 per call · about 80 posts per page |
| [Pinterest trend reports](https://okdata.online/apis/pinterest/trend_reports/list/) | `pinterest.list.trend_reports` | Topic[] | $0.0025 per call · about 10 results per page |
| [Pinterest trending topics](https://okdata.online/apis/pinterest/topics/trending/) | `pinterest.trending.topics` | Topic[] | $0.0025 per call · about 10 results per page |
| [Pinterest trending product categories](https://okdata.online/apis/pinterest/product_categories/trending/) | `pinterest.trending.product_categories` | ProductCategory[] | $0.0025 per call · about 60 results per page |
| [Pinterest account](https://okdata.online/apis/pinterest/users/get/) | `pinterest.get.user` | Account | $0.0035 per call |
| [Pinterest account search](https://okdata.online/apis/pinterest/users/search/) | `pinterest.search.users` | Account[] | $0.06 per call · about 50 accounts per page |
| [Pinterest account's saved pins](https://okdata.online/apis/pinterest/users/saved_pins/list/) | `pinterest.list.user_saved_pins` | Post[] | $0.0025 per call · about 25 posts per page |

## Good for

- Content research: `pinterest.search.pins`, `pinterest.get.pin`, `pinterest.boards.pins.list`, `pinterest.list.user_pins`, `pinterest.list.user_idea_pins`, `pinterest.search.user_pins`, `pinterest.related.pins`, `pinterest.related.board_pins`, `pinterest.search.pins_by_image`, `pinterest.trending.keywords`, `pinterest.list.today_articles`, `pinterest.list.featured_boards`, `pinterest.search.interests`, `pinterest.get.board`, `pinterest.search.boards`, `pinterest.list.user_boards`, `pinterest.list.board_newest_pins`, `pinterest.list.board_sections`, `pinterest.list.section_pins`, `pinterest.list.pin_comments`, `pinterest.get.interest`, `pinterest.list.interest_pins`, `pinterest.list.user_saved_pins`
- Trend research: `pinterest.search.pins`, `pinterest.related.pins`, `pinterest.related.board_pins`, `pinterest.list.pin_keywords`, `pinterest.trending.keywords`, `pinterest.list.product_categories`, `pinterest.history.product_category`, `pinterest.list.today_articles`, `pinterest.list.featured_boards`, `pinterest.search.interests`, `pinterest.search.boards`, `pinterest.related.keywords`, `pinterest.list.keyword_refinements`, `pinterest.get.keyword_audience`, `pinterest.history.related_keywords`, `pinterest.list.seasonal_moments`, `pinterest.list.interests`, `pinterest.get.interest`, `pinterest.list.interest_pins`, `pinterest.list.trend_reports`, `pinterest.trending.topics`, `pinterest.trending.product_categories`
- Product research: `pinterest.search.pins`, `pinterest.search.pins_by_image`, `pinterest.list.pin_keywords`, `pinterest.trending.keywords`, `pinterest.list.product_categories`, `pinterest.history.product_category`, `pinterest.search.products`, `pinterest.list.keyword_refinements`, `pinterest.trending.product_categories`
- Competitor monitoring: `pinterest.get.pin`, `pinterest.boards.pins.list`, `pinterest.list.user_pins`, `pinterest.list.user_idea_pins`, `pinterest.search.user_pins`, `pinterest.get.merchant`, `pinterest.search.products`, `pinterest.get.board`, `pinterest.list.user_boards`, `pinterest.list.board_newest_pins`, `pinterest.get.user`, `pinterest.search.users`, `pinterest.list.user_saved_pins`
- Word of mouth: `pinterest.list.pin_comments`, `pinterest.list.comment_replies`
- Ad intelligence: `pinterest.get.keyword_audience`, `pinterest.list.seasonal_moments`
- Creator discovery: `pinterest.get.user`, `pinterest.search.users`
