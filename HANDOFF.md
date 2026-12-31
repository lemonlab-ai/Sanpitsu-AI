# Project Handoff

## Last Updated

2026-12-31

## Last Agent

Claude Code (Claude Opus 5.6)

## Current Branch

docs/agent-guidelines

## Current Goal

補上 AI 協作規範，記錄與官方網站的整合方式。

## Completed

- 盤點程式、素材授權與部署方式
- 確認原始碼可以重現線上版本
- 新增協作與整合文件，沒有修改程式與素材

## In Progress

Pull Request 等待負責人檢查。

## Next Tasks

- 校訂全文索引與異體字
- 評估日文介面，目前是繁體中文

## Technical Decisions

- 由官方網站 repository 發布 `/sanpitsu/`，這裡不啟用 Pages

## Known Issues

- 線上檔案約 16 MB，行動網路第一次載入較慢
- Windows 建置會產生 CRLF，比對檔案時要留意

## Test Results

- macOS、Python 3 執行 `build.py` 通過：294 字、2813 條路徑。

## Deployment Status

線上 `/sanpitsu/` 正常，內容對應 `d5363d3`。
