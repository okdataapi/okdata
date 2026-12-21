# GitHub API

> Public code repositories: repository details, an account's repositories, trending repositories, issues and pull requests, issue search and comments.

Canonical page: https://okdata.online/apis/github/

6 endpoints, $0.0025 to $0.005 per call. Region: Global. No GitHub login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [GitHub repository details](https://okdata.online/apis/github/repos/get/) | `github.repos.get` | Post | $0.0025 per call |
| [GitHub account repositories](https://okdata.online/apis/github/users/repos/list/) | `github.users.repos.list` | Post[] | $0.0025 per call · about 30 posts per page |
| [GitHub trending repositories](https://okdata.online/apis/github/repos/trending/) | `github.repos.trending` | Post[] | $0.0025 per call · about 25 posts per page |
| [GitHub repository issues and pull requests](https://okdata.online/apis/github/repos/issues/list/) | `github.repos.issues.list` | Post[] | $0.0025 per call · about 30 posts per page |
| [GitHub issue search](https://okdata.online/apis/github/issues/search/) | `github.issues.search` | Post[] | $0.005 per call · about 30 posts per page |
| [GitHub issue comments](https://okdata.online/apis/github/issues/comments/list/) | `github.issues.comments.list` | Comment[] | $0.0025 per call · about 30 comments per page |

## Good for

- Competitor monitoring: `github.repos.get`, `github.users.repos.list`, `github.repos.issues.list`
- Product research: `github.repos.get`, `github.users.repos.list`, `github.repos.trending`
- Trend research: `github.repos.trending`
- Word of mouth: `github.repos.issues.list`, `github.issues.search`, `github.issues.comments.list`
- Content research: `github.issues.search`
