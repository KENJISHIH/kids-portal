"""家長設定的功能測試，用假的專屬代碼：uv run --with playwright python tests/test_parent.py"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).parent.parent
U = "https://claude.ai/artifact/77NfqmQ2AE7QBhiAGGQiju"
FAKE = U + "#kid-test-" + "a1" * 99 + "b"
shot = sys.argv[1] if len(sys.argv) > 1 else None

with sync_playwright() as p:
    ran = 0
    for kind in (p.webkit, p.chromium):
        try:
            b = kind.launch()
        except Exception as e:
            print("略過", kind.name, str(e).splitlines()[0]); continue
        ran += 1
        pg = b.new_context(viewport={"width": 820, "height": 1180}).new_page()
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        # 用固定網址供應檔案，不必起 server
        pg.route("https://portal.test/**", lambda r: r.fulfill(path=str(ROOT / (r.request.url.split("?")[0].split("/", 3)[3] or "index.html"))))
        pg.goto("https://portal.test/")
        card = pg.locator(f'a[data-url="{U}"]')
        box = pg.locator("#plink"); save = pg.get_by_role("button", name="記住"); href = lambda: card.get_attribute("href")
        assert href() == U and not box.is_visible()
        pg.locator("#parent summary").click()
        for bad in ("", U, U + "#x"):
            box.fill(bad); save.click(); assert href() == U, bad
        # 前面的網址寫法不同也要收（iPad 實際踩到）：只認後面的專屬代碼，一律接回固定網址
        code = FAKE.split("#")[1]
        for v in (U + "/#" + code, U + "?via=x#" + code, U + "%23" + code, "https://claude.ai/public/artifacts/abc#" + code, code):
            box.fill(v); save.click(); assert href() == FAKE, v[:70]
            pg.get_by_role("button", name="清除").click(); assert href() == U
        box.fill("給你：\n" + FAKE[:120] + "\n" + FAKE[120:]); save.click()
        assert href() == FAKE and box.input_value() == ""
        assert FAKE not in pg.locator("main").inner_text()
        if shot: pg.locator("#parent").scroll_into_view_if_needed(); pg.screenshot(path=f"{shot}/portal-{kind.name}.png")
        pg.reload(); assert href() == FAKE, "重開後沒記住"
        pg.locator("#parent summary").click(); pg.get_by_role("button", name="清除").click()
        assert href() == U; pg.reload(); assert href() == U
        assert not errs, errs
        print("✓", kind.name); b.close()
    assert ran, "沒有可用的瀏覽器"
