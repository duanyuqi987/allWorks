# P081 上游源码索引

课程周次 W43。真实提交为 abadc771cdadacb4de16dc59dd8faf748ee82ab6，Git 树有 778 条文件或子模块记录。

[固定提交](https://github.com/github/github-mcp-server/tree/abadc771cdadacb4de16dc59dd8faf748ee82ab6) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W43/P081_github-mcp-server/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [cmd/github-mcp-server/feature_flag_docs.go](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/cmd/github-mcp-server/feature_flag_docs.go)
- [cmd/github-mcp-server/generate_docs.go](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/cmd/github-mcp-server/generate_docs.go)
- [cmd/github-mcp-server/helpers.go](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/cmd/github-mcp-server/helpers.go)
- [cmd/github-mcp-server/list_scopes.go](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/cmd/github-mcp-server/list_scopes.go)
- [cmd/github-mcp-server/main.go](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/cmd/github-mcp-server/main.go)
- [cmd/github-mcp-server/main_test.go](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/cmd/github-mcp-server/main_test.go)
- [cmd/github-mcp-server/version.go](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/cmd/github-mcp-server/version.go)
- [cmd/github-mcp-server/version_test.go](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/cmd/github-mcp-server/version_test.go)
- [cmd/mcpcurl/main.go](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/cmd/mcpcurl/main.go)
- [cmd/mcpcurl/main_test.go](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/cmd/mcpcurl/main_test.go)
- [cmd/mcpcurl/README.md](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/cmd/mcpcurl/README.md)
- [internal/buildinfo/buildinfo.go](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/internal/buildinfo/buildinfo.go)

本类识别 618 条。

## 依赖与许可证

- [Dockerfile](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/Dockerfile)
- [go.mod](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/go.mod)
- [LICENSE](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/LICENSE)
- [README.md](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/README.md)

本类识别 4 条。

## 官方示例线索

此索引未识别到匹配文件。

## 测试与持续集成线索

- [.github/workflows/close-inactive-issues.yml](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/.github/workflows/close-inactive-issues.yml)
- [.github/workflows/code-scanning.yml](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/.github/workflows/code-scanning.yml)
- [.github/workflows/docker-publish.yml](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/.github/workflows/docker-publish.yml)
- [.github/workflows/docs-check.yml](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/.github/workflows/docs-check.yml)
- [.github/workflows/go.yml](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/.github/workflows/go.yml)
- [.github/workflows/goreleaser.yml](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/.github/workflows/goreleaser.yml)
- [.github/workflows/issue-triage.lock.yml](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/.github/workflows/issue-triage.lock.yml)
- [.github/workflows/issue-triage.md](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/.github/workflows/issue-triage.md)
- [.github/workflows/license-check.yml](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/.github/workflows/license-check.yml)
- [.github/workflows/lint.yml](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/.github/workflows/lint.yml)
- [.github/workflows/mcp-diff.yml](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/.github/workflows/mcp-diff.yml)
- [.github/workflows/pr-triage-dispatch.yml](https://github.com/github/github-mcp-server/blob/abadc771cdadacb4de16dc59dd8faf748ee82ab6/.github/workflows/pr-triage-dispatch.yml)

本类识别 15 条。
