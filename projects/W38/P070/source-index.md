# P070 上游源码索引

课程周次 W38。真实提交为 dc89231329ee47833ef13ef96e6f4bf87066a900，Git 树有 1603 条文件或子模块记录。

[固定提交](https://github.com/firecrawl/firecrawl/tree/dc89231329ee47833ef13ef96e6f4bf87066a900) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W38/P070_firecrawl/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [examples/attributes-extraction-js-sdk.js](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/examples/attributes-extraction-js-sdk.js)
- [examples/attributes-extraction-python-sdk.py](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/examples/attributes-extraction-python-sdk.py)
- [apps/api/.dockerignore](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/apps/api/.dockerignore)
- [apps/api/.env.example](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/apps/api/.env.example)
- [apps/api/.gitattributes](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/apps/api/.gitattributes)
- [apps/api/.gitignore](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/apps/api/.gitignore)
- [apps/api/.oxfmtrc.json](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/apps/api/.oxfmtrc.json)
- [apps/api/audit-ci.jsonc](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/apps/api/audit-ci.jsonc)
- [apps/api/Dockerfile](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/apps/api/Dockerfile)
- [apps/api/knip.config.ts](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/apps/api/knip.config.ts)
- [apps/api/oxlint.config.ts](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/apps/api/oxlint.config.ts)
- [apps/api/package.json](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/apps/api/package.json)

本类识别 1518 条。

## 依赖与许可证

- [LICENSE](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/LICENSE)
- [README.md](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/README.md)

本类识别 2 条。

## 官方示例线索

- [examples/attributes-extraction-js-sdk.js](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/examples/attributes-extraction-js-sdk.js)
- [examples/attributes-extraction-python-sdk.py](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/examples/attributes-extraction-python-sdk.py)
- [apps/js-sdk/example.js](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/apps/js-sdk/example.js)
- [apps/js-sdk/example.ts](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/apps/js-sdk/example.ts)
- [apps/python-sdk/example.py](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/apps/python-sdk/example.py)
- [examples/claude-3.7-stock-analyzer/claude-3.7-stock-analyzer.py](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/examples/claude-3.7-stock-analyzer/claude-3.7-stock-analyzer.py)
- [examples/claude3.7-web-crawler/claude3.7-web-crawler.py](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/examples/claude3.7-web-crawler/claude3.7-web-crawler.py)
- [examples/claude3.7-web-extractor/claude-3.7-web-extractor.py](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/examples/claude3.7-web-extractor/claude-3.7-web-extractor.py)
- [examples/claude_stock_analyzer/claude_stock_analyzer.py](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/examples/claude_stock_analyzer/claude_stock_analyzer.py)
- [examples/crm_lead_enrichment/crm_lead_enrichment.py](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/examples/crm_lead_enrichment/crm_lead_enrichment.py)
- [examples/deep-research-apartment-finder/apartment_finder.py](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/examples/deep-research-apartment-finder/apartment_finder.py)
- [examples/deepseek-v3-company-researcher/deepseek-v3-extract.py](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/examples/deepseek-v3-company-researcher/deepseek-v3-extract.py)

本类识别 60 条。

## 测试与持续集成线索

- [.github/workflows/deploy-go-service.yaml](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/.github/workflows/deploy-go-service.yaml)
- [.github/workflows/deploy-image-staging.yml](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/.github/workflows/deploy-image-staging.yml)
- [.github/workflows/deploy-image.yml](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/.github/workflows/deploy-image.yml)
- [.github/workflows/deploy-nuq-postgres.yml](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/.github/workflows/deploy-nuq-postgres.yml)
- [.github/workflows/deploy-playwright.yml](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/.github/workflows/deploy-playwright.yml)
- [.github/workflows/docker-build.yml](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/.github/workflows/docker-build.yml)
- [.github/workflows/ghcr-clean.yml](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/.github/workflows/ghcr-clean.yml)
- [.github/workflows/native-rust.yml](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/.github/workflows/native-rust.yml)
- [.github/workflows/npm-audit-claude-remediation.yml](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/.github/workflows/npm-audit-claude-remediation.yml)
- [.github/workflows/npm-audit.yml](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/.github/workflows/npm-audit.yml)
- [.github/workflows/publish-dotnet-sdk.yml](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/.github/workflows/publish-dotnet-sdk.yml)
- [.github/workflows/publish-elixir-sdk.yml](https://github.com/firecrawl/firecrawl/blob/dc89231329ee47833ef13ef96e6f4bf87066a900/.github/workflows/publish-elixir-sdk.yml)

本类识别 70 条。
