# 三筆 · Sanpitsu-AI

以文徵明《摩訶般若波羅蜜多心經》為底本的離線字帖閱讀器。全卷依原稿分 22 欄，含題名 10 字、正文 260 字和落款 24 字。

## 使用

下載並解壓縮儲存庫，直接用瀏覽器開啟 [index.html](index.html)。保留 assets 資料夾與兩個 reader 檔案。也可以在專案根目錄執行以下指令，驗證素材並產生可單獨攜帶的 dist/sanpitsu.html。只需 Python 3.10 以上的標準函式庫。

~~~sh
python build.py
~~~

預設顯示瘦身版。可切換高清原圖、去底原跡、瘦身、硬筆，調整字級和墨色。點選任一字查看四版對照，方向鍵切換前後字，Esc 關閉。硬筆分筆提供參考，無法從影像確認歷史筆順。全文索引和異體字尚待校訂。此版提供閱覽及臨寫參考，未提供手寫存檔。

## 檔案與來源

- reader.js 與 reader.css 負責操作與排版。程式授權見 [AGPL-3.0](LICENSE)。
- [克利夫蘭藝術博物館 1963.102](https://www.clevelandart.org/art/1963.102) 公開影像（CC0）分幅 16、17 經裁切、去紙色及局部縮細後，以 WebP 存於 assets/wen。原圖模式是裁片預覽。每筆資料的 source、box 記錄分幅與原始像素框。
- [字形資料](assets/wen/glyphs.js) 由手繪路徑及 [Make Me a Hanzi](https://github.com/skishore/makemeahanzi) 的 graphics.txt 選字調形而成。衍生字形依文鼎公眾授權書提供，可修改與再散布，不附保證。© 1999 Arphic Technology Co., Ltd.。詳見 [來源聲明](assets/wen/COPYING)、[繁中授權](assets/wen/zh_TW.UTF-8.txt)及[英文授權](assets/wen/english.txt)。
