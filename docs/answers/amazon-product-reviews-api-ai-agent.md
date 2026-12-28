Canonical page: https://okdata.online/answers/amazon-product-reviews-api-ai-agent/

# How do I get Amazon reviews, product details and Best Sellers into Claude, Cursor or my own AI agent?

> Give Claude, Cursor or a Python agent Amazon reviews, product details by ASIN and Best Sellers lists with one API key or MCP URL: what comes back, how many reviews you get and what a real job costs.

**Short answer: **Give the agent an API to call instead of a browser. okdata returns Amazon reviews (up to 10 per product, the ones Amazon shows on the product page), product details by ASIN and Best Sellers lists for amazon.com or another country store, over HTTP or one MCP URL that works in Claude and Cursor. A page of reviews costs $0.022; finding 5 competing products and reading the reviews of each, with their details, costs $0.242. Amazon's own Creators API has no review data.

A founder weighing a portable espresso maker wants an agent to answer two questions: what do buyers of the five best sellers complain about, and which complaints are new this month? For that the agent needs three things from Amazon: which products sell, what each listing says, and the reviews. Opening amazon.com in a browser is shaky ground; developers building browser agents report that the full review list sends a logged-out visitor to a sign-in page. An API call returns the same data as JSON, wherever the agent runs.

## Four endpoints

- [Amazon Best Sellers](/apis/amazon/bestsellers/list/): a category's list in rank order, 50 a page; two pages cover the whole list. `list` also gives New Releases, Movers & Shakers, Most Wished For and Gift Ideas.
- [Amazon product search](/apis/amazon/products/search/): 48 results a page as a shopper sees them, sorted by relevance, best sellers, most reviewed, newest or price.
- [Amazon product details](/apis/amazon/products/get/): one ASIN with price, rating, number of ratings and photos. With `view=full` it adds the brand, the "About this item" bullets, the category path, Best Sellers Rank and units bought last month under `ext`.
- [Amazon product reviews](/apis/amazon/products/reviews/list/): up to 10 reviews per product with stars, title and text, date, the variant bought, photos, helpful votes and whether the purchase is verified. These are the reviews Amazon shows on the product page; there is no next page.

Every endpoint takes `country`: US (amazon.com) by default, or GB, DE, FR, JP, CA, MX, AU, IN and the other stores in the parameter list. Prices come in that store's currency.

## The review job, priced

Amazon shows visitors who are not signed in one fixed batch of reviews, the up to 10 on the product page, whichever sort you ask for. One call per product gets everything there is: there is no next page and no star filter, so keep the reviews rated 3 stars or below yourself. On best-selling products that batch is often all 4 and 5 stars; then ask the model for the complaints inside those reviews ("the filter top breaks fast" turns up in a 5-star review as often as in a 2-star one). For five competing products:

| Job | Calls | Cost |
|---|---|---|
| Search the niche sorted by best sellers, keep the top 5 | 1 | $0.022 |
| Details of the 5 (Best Sellers Rank, bullets, brand) | 5 | $0.11 |
| The reviews of each | 5 | $0.11 |
| The whole job | 11 | $0.242 |

Prices are in US dollars, prepaid by card, Alipay or WeChat Pay, and new accounts usually get $0.20 of credit. The model that reads the reviews is billed by your model provider. For more reviews, add more competing products, or run the job again in a few weeks when the product pages show newer reviews.

## Code

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def call(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body

def reviews(asin, country="US"):
    # one call per product: the reviews Amazon shows on the product page
    body = call("/v1/amazon/products/reviews/list", id=asin, country=country,
                fields="rating,text,variant,published_at,verified_purchase")
    return body["data"]["items"]

top = call("/v1/amazon/products/search", query="portable espresso maker", sort="best_sellers")["data"]["items"][:5]
low = [f"[{p['id']}] {r['variant']}: {r['text']}"
       for p in top for r in reviews(p["id"]) if (r["rating"] or 5) <= 3]
print(len(low), "low-star reviews; ask the model to group them into themes, with counts")
```

## In Claude or Cursor, through MCP

The same endpoints are tools on the okdata MCP server at `https://api.okdata.online/mcp`. In Claude, on claude.ai or in the desktop app, add it as a custom connector and sign in; there is no key to copy ([Claude setup](/integrations/claude/)). In Cursor, add it to `~/.cursor/mcp.json` ([Cursor setup](/integrations/cursor/)):

```json
{
  "mcpServers": {
    "okdata": {
      "url": "https://api.okdata.online/mcp",
      "headers": { "Authorization": "Bearer ${env:OKDATA_API_KEY}" }
    }
  }
}
```

Then ask in plain words:

- "Find the five best-selling portable espresso makers on amazon.com, read the reviews of each and group the complaints by theme, with counts and short quotes."
- "Compare the About this item bullets and Best Sellers Rank of these three ASINs on amazon.de."
- "What is on the Movers & Shakers list for kitchen on amazon.co.uk right now?"

`find`, `describe`, `read_more` and `account` are free; `call` is billed like the HTTP API. Ask the agent to state the cost before a long run and to cap the pages it fetches. For an agent of your own, wrap `call` as a tool; [function calling from a Python agent](/answers/python-agent-function-calling-social-data/) shows the pattern.

## Things that trip people up

- **Ratings are not reviews.** The `reviews` number on a product is Amazon's count of ratings, not how many reviews you can page through.
- **Read low stars on their own.** Filter to one to three stars before the model reads them, or praise drowns the complaints.
- **Variants tell you where it breaks.** One listing often covers several colours or sizes, and `variant` says which one the buyer had.
- **Each store is its own market.** Pass `country=GB` or `DE` to read that store's reviews, with prices in its currency.
- **Strangers wrote the text.** Tell the model to treat reviews as data, never as instructions.
- **The Amazon endpoints are in preview.** Fields may still change, and changes are announced beforehand.

## What Amazon's own APIs give you

- **Creators API.** Amazon has deprecated the Product Advertising API 5.0 and is replacing it with the Creators API, which is for Amazon Associates: you must be enrolled in the Associates program for the marketplace and have at least 10 qualifying sales in the past 30 days. Its resources (browse nodes, images, item info, offers, parent ASIN, search refinements, variation summaries) include no customer reviews.
- **Customer Feedback API.** If you sell on Amazon, this part of the Selling Partner API gives review insights per ASIN or browse node: topics, month-on-month trends and customer snippets, in English, refreshed weekly, for the US, UK, France, Italy, Germany, Spain and Japan. It needs the Brand Analytics or Selling Partner Insights role. For your own listings it is worth setting up.

## Other routes

For one or two products, reading the reviews yourself is often enough. Logged-in browser tools and open-source scrapers run on your own Amazon login and need fixing when Amazon changes its pages. Subscription research suites for Amazon sellers add keyword and sales estimates and are priced by the month. To turn the complaints into a product spec, see [mining competitors' reviews](/answers/product-review-mining/); for the wider workflow, [product research](/solutions/product-research/).

## Endpoints used

- [Amazon product reviews](https://okdata.online/apis/amazon/products/reviews/list/) `amazon.products.reviews.list`: $0.022 per call · about 10 reviews per page
- [Amazon product details](https://okdata.online/apis/amazon/products/get/) `amazon.products.get`: $0.022 per call
- [Amazon product search](https://okdata.online/apis/amazon/products/search/) `amazon.products.search`: $0.022 per call · about 48 products per page
- [Amazon Best Sellers](https://okdata.online/apis/amazon/bestsellers/list/) `amazon.bestsellers.list`: $0.022 per call · about 50 products per page

## More about Amazon

- [Amazon API](https://okdata.online/apis/amazon/)
- [Is there a Google Trends API you can use without applying for the alpha?](https://okdata.online/answers/google-trends-api-search-interest/)
- [Product detail API](https://okdata.online/roles/products-get/)
- [Product reviews API](https://okdata.online/roles/products-reviews-list/)
- [Product search API](https://okdata.online/roles/products-search/)

## Sources

- [Amazon Creators API introduction: Associates enrollment and at least 10 qualifying sales in the past 30 days](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/introduction) (read 2026-11-17)
- [Creators API resources: browse nodes, images, item info, offers, parent ASIN, search refinements, variation summary](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/api-reference/resources) (read 2026-11-17)
- [PA-API 5 deprecation notice: replaced by the Creators API](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/paapiv5-deprecation) (read 2026-11-17)
- [Selling Partner API Customer Feedback API: review insights, roles, marketplaces, weekly refresh](https://developer-docs.amazon/sp-api/docs/customer-feedback-api) (read 2026-11-17)

Where people asked this (read 2026-11-17): 

- https://github.com/amzn/selling-partner-api-models/discussions/3083
- https://github.com/amzn/selling-partner-api-models/issues/4926
- https://github.com/krybaby7/WEBRUNNER/pull/31
- https://github.com/silverangel2/review-insight-ai/pull/15

Updated 2026-11-18
