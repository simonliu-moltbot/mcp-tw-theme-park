# mcp-tw-theme-park

台灣主題樂園 (觀光遊樂業) 資訊與活動好康 MCP Server。

## 功能
- 列出全台主題樂園名單與詳細資訊 (地址、電話、環保政策等)
- 查詢主題樂園最新活動與優惠方案
- 關鍵字搜尋特定樂園或活動

## 資料來源
- [政府資料開放平臺 - 觀光遊樂業活動好康](https://data.gov.tw/dataset/128805)
- [政府資料開放平臺 - 觀光遊樂業環境資源資料](https://data.gov.tw/dataset/41444)

## 安裝

```bash
pip install -r requirements.txt
```

## 配置

### Claude Desktop
在 `claude_desktop_config.json` 中加入：
```json
{
  "mcpServers": {
    "mcp-tw-theme-park": {
      "command": "python",
      "args": ["/絕對路徑/到/src/server.py"]
    }
  }
}
```

### Dive
- **Type**: `stdio`
- **Command**: `python` (或 venv 中的 python 路徑)
- **Args**: `/絕對路徑/到/src/server.py`
