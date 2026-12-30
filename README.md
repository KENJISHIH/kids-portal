# kids-portal 學習小天地

小朋友的學習入口頁：把常用的學習網站收成一頁大按鈕，加到 iPad 主畫面後，點圖示就是全螢幕入口，沒有網址列和書籤側邊欄，只看得到放進來的東西。

## Stack

純靜態：`index.html`（vanilla JS）＋ `links.js`（所有連結）＋ `icon-180.png`。無 build、無依賴。

## 增減連結

只改 `links.js`，不動 `index.html`。每個連結：`title`、`icon`（emoji）、`url`（必須 https）；選填 `sub`（小字）、`img`（同資料夾的圖檔，取代 emoji）、`ruby`（逐字注音 `[["國","ㄍㄨㄛˊ"],...]`，字要和 title 一致）。每週新增 Wordwall 就在 `english` 群組複製一筆。

## 公開頁的規則

頁面公開（GitHub Pages），所以 `links.js` 不放小孩名字、帳號、信箱（測試會擋）。有登入鎖的服務（跟讀機）只放網址，進去由 Cloudflare Access 擋。

需要專屬連結的網站：`links.js` 只放一般網址並加 `"private": true`，專屬連結由家長在頁面最下面「家長設定」貼一次，只存在那台裝置的 localStorage。

## 啟動

直接雙擊 `index.html` 就能開，不需要伺服器。

## 測試

    python3 tests/check_links.py            # 結構檢查（https、重複、ruby 對字、個資）
    python3 tests/check_links.py --online   # 另外用 curl 檢查每個連結（Wordwall 回 403 只警告）

    uv run --with playwright python tests/test_parent.py   # 家長設定（WebKit／Chromium）

重做圖示：`python3 tools/make_icon.py`。

## 放到 iPad

iPad Safari 開網址 → 分享 → 加入主畫面。
