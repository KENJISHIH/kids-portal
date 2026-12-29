"""links.js 結構檢查（單元）＋ 連結連線檢查（加 --online）。
用法：python3 tests/check_links.py [--online]
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
raw = (ROOT / "links.js").read_text(encoding="utf-8")
data = json.loads(raw.split("window.PORTAL =", 1)[1].rstrip().rstrip(";"))
errors = []
seen = set()

assert data.get("title"), "缺 title"
for g in data["groups"]:
    for key in ("id", "name", "bopomofo", "color", "items"):
        if not g.get(key):
            errors.append(f"群組 {g.get('id')} 缺 {key}")
    if len(g["name"]) != len(g["bopomofo"].split(" ")):
        errors.append(f"群組 {g['id']} 注音數量與字數不符")
    for it in g["items"]:
        t = it.get("title", "?")
        if not it.get("url", "").startswith("https://"):
            errors.append(f"{t}：url 必須是 https")
        if not it.get("icon"):
            errors.append(f"{t}：缺 icon")
        if it["url"] in seen:
            errors.append(f"{t}：url 重複")
        seen.add(it["url"])
        if "ruby" in it and "".join(c for c, _ in it["ruby"]) != t:
            errors.append(f"{t}：ruby 字與 title 不一致")

        if "#" in it.get("url", ""):
            errors.append(f"{t}：url 不能帶 # 後面的專屬代碼（這頁公開），改用 private: true")

# 公開頁不得出現個資
for bad in ("心心", "Ariel", "kenjishih@", "camao"):
    if bad in raw:
        errors.append(f"links.js 含不該公開的字：{bad}")

if "--online" in sys.argv:
    for u in sorted(seen):
        # 用 curl：python.org 版 Python 沒有系統根憑證
        out = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-m", "15", "-A", "Mozilla/5.0",
             "-w", "%{http_code}", u], capture_output=True, text=True)
        code = int(out.stdout or 0)
        # 403 多半是對方（如 Wordwall）擋腳本，真人瀏覽器正常，只警告
        ok = code in (200, 301, 302, 303, 307, 403)
        print(("OK  " if code != 403 else "WARN") if ok else "FAIL", code, u)
        if not ok:
            errors.append(f"連線失敗：{u} → {code}")

if errors:
    print("\n".join("✗ " + e for e in errors))
    sys.exit(1)
print(f"✓ {len(seen)} 個連結結構檢查通過")
