# AGENTS.md

用繁體中文與使用者溝通。

## Project Overview

三筆：以文徵明《摩訶般若波羅蜜多心經》為底本的離線字帖閱讀器，共 294 字。

## Brand Positioning

LemonLab.ai 是 Dr.Lemon 的文創科技實驗室，融合文化研究、藝術、書法、AI 與互動設計。
風格：極簡、安靜、知性、留白，對日本讀者友善。避免過度商業化與一般 SaaS 樣板。

## Technology Stack

瀏覽器端純 HTML、CSS、JavaScript。`build.py` 只用 Python 3.10 以上的標準函式庫。

## Directory Structure

```text
index.html, reader.js, reader.css  閱讀器
assets/wen/glyphs.js               294 筆字形與來源座標
assets/wen/{original,ink,slim}/    三種字圖，各 294 張
assets/wen/columns.txt             全文與分欄
build.py                           驗證素材並產生單一 HTML
dist/                              產物，不進 Git
```

## Development Commands

```bash
python3 build.py     # Windows 用 py build.py，輸出 dist/sanpitsu.html
```

## Coding Standards

保持沒有外部 dependencies、可以離線使用。不要為了新功能大幅重寫。

## Design Guidelines

以字跡為主，介面保持安靜。各版字形的來源與限制要讓讀者看得到。

## Testing Requirements

`build.py` 會檢查字數、順序、筆畫與圖檔，必須通過。改操作時，另外試四種版本、方向鍵與 Esc。

## Deployment Strategy

公開網址是 https://lemonlab-ai.github.io/sanpitsu/ ，由官方網站 repository 發布。流程見 `docs/integration.md`。

## Security Requirements

- 不提交 API key、token、SSH key、`.env`、私人素材或原始研究資料。
- 不擅自改變 repository 的公開或私人狀態。
- commit 前檢查 `git diff --cached`。
- 這是 **Public** repository。研究資料集、未授權書法素材與私人檔案不得加入。

## Content Ownership

程式為 AGPL-3.0。書法影像來自 Cleveland Museum of Art 1963.102（CC0）。衍生字形依 Arphic Public License，須保留 `assets/wen` 的授權文件。

## Current Constraints

- 保持公開網址 `/sanpitsu/` 不變。
- 不要在這個 repository 另外開啟 GitHub Pages，否則會多出第二個公開網址。
- 全文索引與異體字尚待校訂，硬筆筆順只是參考。

## Cross-Agent Handoff Rules

1. 開始前讀 `HANDOFF.md`，並核對 `git status -sb`、`git log -3` 與遠端。內容不一致時以程式碼為準。
2. 保留其他人或工具未提交的修改，不要混進自己的 commit。
3. 每完成一個階段就更新 `HANDOFF.md`。只寫真的做過、測過的事；沒跑的測試就寫沒跑。
4. 分支用 `feature/*`、`fix/*`、`docs/*`、`refactor/*`，commit 用 Conventional Commits。禁止 force push。
