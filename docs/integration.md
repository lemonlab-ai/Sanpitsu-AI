# 與官方網站的整合

Repository 名稱是 `Sanpitsu-AI`，但公開路徑是 `/sanpitsu/`。因此由官方網站 repository 放置建置好的檔案，這裡不啟用 GitHub Pages。

## 目前狀態

2026-12-31 以 commit `d5363d3` 重新建置，與線上的 `/sanpitsu/` 比對：除了換行符號（線上為 CRLF）之外，內容完全相同。

## 更新線上版本

兩個 repository 放在同一層資料夾時：

```bash
python3 build.py
cp dist/sanpitsu.html ../lemonlab-ai.github.io/sanpitsu/index.html
cp LICENSE ../lemonlab-ai.github.io/sanpitsu/LICENSE
```

Windows PowerShell 用 `py build.py` 與 `Copy-Item`。

接著在官方網站 repository 開 branch，更新 README 中的來源 commit，再開 Pull Request。

## 之後再考慮

更新變頻繁時，可以改用 GitHub Actions 自動開 Pull Request。這需要跨 repository 的權限，目前手動更新比較簡單，也比較安全。
