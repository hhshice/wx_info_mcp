# 微信公众号信息搜索 MCP

一个基于 MCP 的微信公众号公开文章搜索与正文提取服务。搜索使用搜狗公开页面，不需要微信登录；页面结构、访问策略和限流可能变化，搜索结果及正文可用性取决于上游服务。

本项目基于 [fancyboi999/weixin_search_mcp](https://github.com/fancyboi999/weixin_search_mcp) 整理，并增加了对新版搜狗搜索结果页的解析。上游 `pyproject.toml` 声明 MIT，但上游仓库当前版本未包含 `LICENSE` 文件；公开再分发前请核实许可与归属要求。

## 环境要求

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## 安装与运行

在项目根目录运行以下命令（Windows、macOS、Linux 均可）：

```sh
uv sync --locked
```

启动 MCP stdio 服务（供 MCP 客户端直接启动）：

```sh
uv run weixin_search_mcp --transport stdio
```

或启动本地 HTTP 服务：

```sh
uv run weixin_search_mcp --transport http --host 127.0.0.1 --port 8809
```

MCP HTTP 地址为 `http://127.0.0.1:8809/mcp`。需要让局域网或容器外部访问时，可将 host 改为 `0.0.0.0`，并自行配置网络访问控制。

### MCP 客户端配置示例

将 `<项目绝对路径>` 替换成此项目所在目录。Windows JSON 路径中的反斜杠需要写成双反斜杠。

```json
{
  "mcpServers": {
    "wx_info_mcp": {
      "command": "uv",
      "args": [
        "--directory",
        "<项目绝对路径>",
        "run",
        "weixin_search_mcp",
        "--transport",
        "stdio"
      ]
    }
  }
}
```

## MCP 工具

- `weixin_search(query, page=1)`：搜索一页文章，返回标题、文章链接、发布时间和页码。
- `weixin_search_all(query, max_pages=10)`：按页搜索并汇总结果。请控制请求频率。
- `get_weixin_article_content(real_url, referer=null)`：尝试提取公开文章正文。

搜索结果直接包含 `mp.weixin.qq.com` 文章链接。文章可能已删除、受限或无法提取；调用方应检查正文结果是否包含失败提示。

## 测试

```sh
uv run python -m unittest discover -s tests -v
```

## Docker

构建并以 stdio 方式启动：

```sh
docker build -t wx-info-mcp .
docker run --rm -i wx-info-mcp
```

## 注意事项

- 服务只面向公开可访问内容，不提供微信账号登录或登录态管理。
- 搜狗页面或访问策略变化时，搜索解析可能需要更新；遇到验证、限流或空结果时不要通过规避措施强行请求。
- 抓取正文时请遵守来源规则、版权要求及适用法律法规。
