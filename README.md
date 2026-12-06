<!-- mcp-name: io.github.L00PLeGeNd/witnis -->

# Witnis

[![M8ven Score](https://m8ven.ai/badge/mcp/l00plegend/witnis)](https://m8ven.ai/mcp/l00plegend/witnis?s=readme)

Local **blast radius** for coding agents — index a repo, see what a change touches, put the same envelope on a PR. Search name: **witnis-dev**.

```bash
uvx witnis demo
```

That indexes a packaged sample and prints a look card (callers / impact) with **no clone required**.

China mirror: [Gitee · loopisme/witnis](https://gitee.com/loopisme/witnis)（与 GitHub 同步；安装仍推荐 `uvx witnis` / PyPI）。  
中文说明：[README.zh-CN.md](README.zh-CN.md)

## What grep misses

On [spring-petclinic](https://github.com/spring-projects/spring-petclinic) @ `500158f`, `git grep -lw Person -- '*.java'` hits five files. None of them are `OwnerController`, `PetController`, or `VisitController` — those only talk about `Owner`.

`witnis impact Person` follows `Owner extends Person` into those controllers.

```bash
witnis index .
witnis impact Person --plain
```

<p align="center">
  <img src="./docs/assets/blast-radius.svg" alt="git grep Person finds five files; witnis impact Person reaches OwnerController, PetController, VisitController" width="960"/>
</p>

## MCP (one runtime)

Public tools: `index`, `look`, `impact`, `verify`. Ask the agent to index, then impact.

```json
{
  "mcpServers": {
    "witnis": {
      "command": "uvx",
      "args": ["witnis", "mcp"],
      "env": {
        "WITNIS_DB": "${workspaceFolder}/.witnis/index.sqlite"
      }
    }
  }
}
```

Optional seatbelt (Harnis wrap): `uvx witnis loop-init`.

## PR Action

Paste the full workflow (includes `permissions` + `fetch-depth: 0`). Default verify stays blocked — 0 commands executed.

```yaml
# Drop-in. Zero config besides checkout.
name: Witnis

on:
  pull_request:

permissions:
  contents: read
  pull-requests: write
  checks: write

jobs:
  gate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - uses: L00PLeGeNd/Witnis/.github/actions/pr-gate@v1
```

Sample comment lead:

```markdown
### Blast radius — 3 direct, 2 transitive
- `Owner.java:Owner` —inherits→ `Person`
…

## The agent cannot claim tests passed
**Verify `blocked`.** Commands executed: **0**. `automation_verified: false`.
```

Pin `@v1.11.3` if you do not want floating `@v1`.

## Verify honesty

Verify does nothing until `WITNIS_ALLOW_VERIFY=1` and `--execute`. `automation_verified` means the allowlisted commands ran — not a human review.

## Name

Not [Witnis AB](https://www.witnis.se). Apache-2.0. Listing: [mcprush](https://mcprush.com/l00plegend/witnis-witnis-dev-mcp).

More: [`SECURITY.md`](SECURITY.md) · [`docs/cli-cheatsheet.md`](docs/cli-cheatsheet.md) · [`docs/trusted-agent-loop.md`](docs/trusted-agent-loop.md)

mcp-name: io.github.L00PLeGeNd/witnis
