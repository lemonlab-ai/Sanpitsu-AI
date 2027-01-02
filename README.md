# 三筆 · Sanpitsu-AI

可切換文徵明、施世昱及弘一法師（李叔同）三版。文徵明版以文徵明《摩訶般若波羅蜜多心經》為底本的離線字帖閱讀器。全卷依原稿分 22 欄，含題名 10 字、正文 260 字和落款 24 字。

## 使用

下載並解壓縮儲存庫，直接用瀏覽器開啟 [index.html](index.html)。保留 assets 資料夾與兩個 reader 檔案。也可以在專案根目錄執行以下指令，驗證素材並產生可單獨攜帶的 dist/offline/sanpitsu.html。只需 Python 3.10 以上的標準函式庫。

~~~sh
python build.py
~~~

預設顯示瘦身版。可切換高清原圖、去底原跡、瘦身、硬筆，調整字級和墨色。點選任一字查看四版對照，方向鍵切換前後字，Esc 關閉。兩個攝影版本的第四模式為字型輪廓。文徵明硬筆分筆提供參考，無法從影像確認歷史筆順。全文索引和異體字尚待校訂。此版提供閱覽及臨寫參考，未提供手寫存檔。

## 檔案與來源

- reader.js 與 reader.css 負責操作與排版。程式授權見 [AGPL-3.0](LICENSE)。
- [克利夫蘭藝術博物館 1963.102](https://www.clevelandart.org/art/1963.102) 公開影像（CC0）分幅 16、17 經裁切、去紙色及局部縮細後，以 WebP 存於 assets/wen。原圖模式是裁片預覽。每筆資料的 source、box 記錄分幅與原始像素框。
- [字形資料](assets/wen/glyphs.js) 由手繪路徑及 [Make Me a Hanzi](https://github.com/skishore/makemeahanzi) 的 graphics.txt 選字調形而成。衍生字形依文鼎公眾授權書提供，可修改與再散布，不附保證。© 1999 Arphic Technology Co., Ltd.。詳見 [來源聲明](assets/wen/COPYING)、[繁中授權](assets/wen/zh_TW.UTF-8.txt)及[英文授權](assets/wen/english.txt)。

## 攝影字帖與心經限定字型

| 書家 | 原始照片（閱讀順序） | 字形 | 字型 |
| --- | --- | --- | --- |
| 施世昱 | P1003856.RW2 | 題名 8、正文 260、卷末重題 8 | [TTF](assets/shi/heart.ttf) · [WOFF2](assets/shi/heart.woff2) |
| 弘一法師 | P1003860、3864、3862、3866.JPG（141–144 頁） | 題名 8、正文 260 | [TTF](assets/hongyi/heart.ttf) · [WOFF2](assets/hongyi/heart.woff2) |

兩套各涵蓋 117 個不同索引字。一般輸入顯示第一次出現的字形，另支援「咒」「挂」對應「呪」「罣」。私用區從 U+E000 起依閱讀順序逐字編碼，保留每次落筆差異。直排支援 vhea、vmtx。索引採文徵明版正文通行字，未逐字考訂異體（例如施本咒語的「帝」形索引為「諦」）。題記、印章及小字落款留在校正圖。照片與衍生素材僅供本機研習，公開前請另確認授權。

- originals/ 保留原始檔。extracts/ 保存校正 PNG、預覽 JPG、四頁合覽與逐字樣張。這兩個資料夾均排除於 Git。
- development/ 存放重建程式。assets/shi 與 assets/hongyi 存放閱讀器素材。glyphs.js 的 source 是校正圖檔名主體，box 是左上含、右下不含的像素範圍。columns.txt 的空格保留原稿空位。
- 校正採紙邊實測曲線與逐列、逐行重映射，同時修正可見桶狀彎曲、書頁翹曲及斜拍。未使用鏡頭標定板，輸出比例依照片估算。墨跡採局部亮度差去底，再追蹤外緣與內孔。瘦身僅作臨寫參考。

保留 originals/ 的五張照片，在專案根目錄使用 Python 3.13 重建。只打包閱讀器時直接執行最後一行。

~~~sh
python -m pip install -r development/requirements.txt
python development/rectify.py
python development/glyphs.py
python build.py
~~~

安裝 Node.js、Playwright 與 Edge 後可執行 `node development/check.cjs` 驗證三版閱讀器與離線檔。

## 發布

- `python build.py --web-only` 僅輸出 `dist/web`，供 sanpitsu.lemonlab.ai 部署。只複製閱讀器需要的切片、索引、程式與授權。每次建置會替換此目錄。
- `python build.py` 同時輸出 `dist/offline/sanpitsu.html`。離線檔可直接下載使用。
- PR 和 main 會建置並在 Chromium 測試兩種版本。推送 v 開頭的版本標籤後，GitHub Actions 會發布離線檔、網站 ZIP 與 SHA256SUMS。網站與離線檔均可從對應標籤重建。
- Cloudflare Pages 可直接串接 Git，指令為 `python3 build.py --web-only`，輸出 `dist/web`。若使用 Actions 直接上傳，先建立 Pages 專案，設定變數 CLOUDFLARE_PROJECT、CLOUDFLARE_ACCOUNT_ID 和密鑰 CLOUDFLARE_API_TOKEN（限 Pages 編輯），再手動執行或推送 main。兩種部署方式擇一。
