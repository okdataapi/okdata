# Lobsters API

> The invitation-only tech link community: the stories with the newest comments, the stories linking to a site, and every tag, with votes, comment counts and tags.

Canonical page: https://okdata.online/apis/lobsters/

8 endpoints, $0.0025 to $0.06 per call. Region: Global. No Lobsters login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Lobsters active stories](https://okdata.online/apis/lobsters/stories/active/list/) | `lobsters.list.active_stories` | Post[] | $0.06 per call · about 25 posts per page |
| [Lobsters stories from a site](https://okdata.online/apis/lobsters/domains/stories/list/) | `lobsters.list.domain_stories` | Post[] | $0.06 per call · about 25 posts per page |
| [Lobsters tags](https://okdata.online/apis/lobsters/tags/list/) | `lobsters.list.tags` | Topic[] | $0.007 per call · about 120 results per page |
| [Lobsters front page](https://okdata.online/apis/lobsters/stories/trending/) | `lobsters.trending.stories` | Post[] | $0.0025 per call · about 25 posts per page |
| [Lobsters newest stories](https://okdata.online/apis/lobsters/stories/newest/list/) | `lobsters.list.newest_stories` | Post[] | $0.0025 per call · about 25 posts per page |
| [Lobsters stories by tag](https://okdata.online/apis/lobsters/tags/stories/list/) | `lobsters.list.tag_stories` | Post[] | $0.0025 per call · about 25 posts per page |
| [Lobsters story](https://okdata.online/apis/lobsters/stories/get/) | `lobsters.get.story` | Post | $0.0025 per call |
| [Lobsters story comments](https://okdata.online/apis/lobsters/stories/comments/list/) | `lobsters.list.story_comments` | Comment[] | $0.0025 per call · about 50 comments per page |

## Good for

- Trend research: `lobsters.list.active_stories`, `lobsters.trending.stories`, `lobsters.list.newest_stories`, `lobsters.list.tag_stories`
- Content research: `lobsters.list.active_stories`, `lobsters.list.tags`, `lobsters.trending.stories`, `lobsters.list.newest_stories`, `lobsters.list.tag_stories`, `lobsters.get.story`, `lobsters.list.story_comments`
- Word of mouth: `lobsters.list.domain_stories`, `lobsters.list.story_comments`
- Competitor monitoring: `lobsters.list.domain_stories`
