<!-- mcp-name: io.github.L00PLeGeNd/witnis -->

# Witnis

[![M8ven Score](https://m8ven.ai/badge/mcp/l00plegend/witnis)](https://m8ven.ai/mcp/l00plegend/witnis?s=readme)

给编程 Agent 用的本地 **影响面（blast radius）**：索引仓库、看改动波及谁、把同一套证据挂到 PR。搜索名：**witnis-dev**（与 [Witnis AB](https://www.witnis.se) 无关）。

```bash
uvx witnis demo
```

自带样例，**不用 clone**，立刻打出 look / impact 卡片。

- GitHub：https://github.com/L00PLeGeNd/Witnis  
- Gitee 镜像：https://gitee.com/loopisme/witnis  
- 安装仍走 PyPI：`pip install witnis` / `uvx witnis`

## 比 grep 多看到什么

在 [spring-petclinic](https://github.com/spring-projects/spring-petclinic) @ `500158f` 上，`git grep -lw Person -- '*.java'` 只命中 5 个文件；`OwnerController` / `PetController` / `VisitController` 都搜不到——它们只谈 `Owner`。

`witnis impact Person` 会顺着 `Owner extends Person` 追到这些 Controller。

```bash
witnis index .
witnis impact Person --plain
```

## MCP（一个运行时）

公开工具：`index` · `look` · `impact` · `verify`。让 Agent 先 index，再 impact。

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

可选安全带（Harnis）：`uvx witnis loop-init`。

## PR Action

完整 workflow（含 `permissions` + `fetch-depth: 0`）见英文 README / [`examples/github-actions/witnis-pr-gate.yml`](examples/github-actions/witnis-pr-gate.yml)。默认 **不执行** verify（0 条命令），诚实优先。

## 诚实约定

只有设置了 `WITNIS_ALLOW_VERIFY=1` 且带 `--execute`，verify 才会跑。`automation_verified` 只表示白名单命令跑过了，**不等于人工 Review**。

## 国内说明

| 场景 | 建议 |
| --- | --- |
| 安装 / 升级 | PyPI（清华/阿里云镜像亦可）+ `uvx` |
| 读文档 / 提 Issue | GitHub 或 [Gitee 镜像](https://gitee.com/loopisme/witnis) |
| 代理慢 | 用 Gitee 浏览；包仍从 PyPI 装，避免双源版本漂移 |

更多：[`SECURITY.md`](SECURITY.md) · [`docs/cli-cheatsheet.md`](docs/cli-cheatsheet.md) · [English README](README.md)
