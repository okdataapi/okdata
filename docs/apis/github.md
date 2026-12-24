# GitHub API

> Public code repositories: repository details, an account's repositories, trending repositories, issues and pull requests, issue search and comments, and the MCP servers in GitHub's MCP registry.

Canonical page: https://okdata.online/apis/github/

12 endpoints, $0.0025 to $0.06 per call. Region: Global. No GitHub login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [GitHub repository details](https://okdata.online/apis/github/repos/get/) | `github.repos.get` | Post | $0.0025 per call |
| [GitHub account repositories](https://okdata.online/apis/github/users/repos/list/) | `github.users.repos.list` | Post[] | $0.0025 per call · about 30 posts per page |
| [GitHub trending repositories](https://okdata.online/apis/github/repos/trending/) | `github.repos.trending` | Post[] | $0.0025 per call · about 25 posts per page |
| [GitHub repository issues and pull requests](https://okdata.online/apis/github/repos/issues/list/) | `github.repos.issues.list` | Post[] | $0.0025 per call · about 30 posts per page |
| [GitHub issue search](https://okdata.online/apis/github/issues/search/) | `github.issues.search` | Post[] | $0.005 per call · about 30 posts per page |
| [GitHub issue comments](https://okdata.online/apis/github/issues/comments/list/) | `github.issues.comments.list` | Comment[] | $0.0025 per call · about 30 comments per page |
| [GitHub repository search](https://okdata.online/apis/github/repos/search/) | `github.search.repos` | Post[] | $0.012 per call · about 30 posts per page |
| [GitHub repositories by topic](https://okdata.online/apis/github/topics/repos/list/) | `github.list.topic_repos` | Post[] | $0.012 per call · about 30 posts per page |
| [GitHub repository README](https://okdata.online/apis/github/repos/readme/get/) | `github.get.repo_readme` | Post | $0.0025 per call |
| [GitHub repository releases](https://okdata.online/apis/github/repos/releases/list/) | `github.list.repo_releases` | Post[] | $0.0025 per call · about 30 posts per page |
| [GitHub repository forks](https://okdata.online/apis/github/repos/forks/list/) | `github.list.repo_forks` | Post[] | $0.0025 per call · about 30 posts per page |
| [GitHub MCP server directory](https://okdata.online/apis/github/mcp_servers/list/) | `github.list.mcp_servers` | Post[] | $0.06 per call · about 30 posts per page |

## Good for

- Competitor monitoring: `github.repos.get`, `github.users.repos.list`, `github.repos.issues.list`, `github.search.repos`, `github.list.repo_releases`, `github.list.repo_forks`
- Product research: `github.repos.get`, `github.users.repos.list`, `github.repos.trending`, `github.search.repos`, `github.list.topic_repos`, `github.get.repo_readme`, `github.list.repo_releases`, `github.list.repo_forks`, `github.list.mcp_servers`
- Trend research: `github.repos.trending`, `github.list.topic_repos`, `github.list.mcp_servers`
- Word of mouth: `github.repos.issues.list`, `github.issues.search`, `github.issues.comments.list`
- Content research: `github.issues.search`, `github.get.repo_readme`
