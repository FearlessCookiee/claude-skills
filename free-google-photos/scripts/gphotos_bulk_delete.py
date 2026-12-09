#!/usr/bin/env python3
"""
gphotos-bulk-delete: move many Google Photos items to the trash at once,
chosen by date (everything before a date, or a date range), by driving a real
Chrome window with Playwright. Google's API cannot delete library items, so
this uses the same Shift+click range selection a person would.

Safety: dry run by default. It selects the range, shows the exact count and
the oldest/newest selected item, and only deletes with --yes AND a typed
confirmation. Items go to Google's trash (kept for up to 60 days), nothing is
permanently deleted by this tool.

Usage examples:
  python gphotos_bulk_delete.py --before 2026-01-01            # dry run
  python gphotos_bulk_delete.py --before 2026-01-01 --yes      # really delete
  python gphotos_bulk_delete.py --from 2015-01-01 --before 2016-01-01 --yes
"""
import argparse, datetime as dt, os, re, sys, time
from playwright.sync_api import sync_playwright

MONTHS = {}
for i, names in enumerate([
    ("янв", "jan", "ene", "janv", "jan"), ("фев", "feb", "febr", "févr"), ("мар", "mar", "märz"),
    ("апр", "apr", "avr", "abr"), ("мая", "май", "may", "mai", "mayo"), ("июн", "jun", "juin"),
    ("июл", "jul", "juil"), ("авг", "aug", "août", "ago"), ("сен", "sep", "sept"),
    ("окт", "oct", "okt"), ("ноя", "nov"), ("дек", "dec", "dez", "dic", "déc")], 1):
    for n in names:
        MONTHS[n] = i

LABEL_RX = re.compile(r"(\d{1,2})\s+([^\W\d_]+)\.?(?:\s+(\d{4}))?|([^\W\d_]+)\.?\s+(\d{1,2}),?(?:\s+(\d{4}))?", re.U)


def parse_label_date(label, today):
    """Extract a date from a tile aria-label like '26 сент. 2014 г., 19:54:32' or 'Sep 26, 2014, 7:54 PM'.
    Labels of the current year omit the year."""
    if not label or label.startswith(("Выбрать все", "Select all")):
        return None
    for m in LABEL_RX.finditer(label):
        if m.group(1):
            day, mon, year = int(m.group(1)), m.group(2), m.group(3)
        else:
            mon, day, year = m.group(4), int(m.group(5)), m.group(6)
        key = mon.lower()
        mnum = next((v for k, v in MONTHS.items() if key.startswith(k)), None)
        if mnum and 1 <= day <= 31:
            y = int(year) if year else today.year
            try:
                return dt.date(y, mnum, day)
            except ValueError:
                pass
    return None


JS_TILES = """() => [...document.querySelectorAll('[role=checkbox]')].map((e,i)=>{
  const r=e.getBoundingClientRect(); return {i, label:e.getAttribute('aria-label')||'', top:r.top, left:r.left,
  w:r.width, checked:e.getAttribute('aria-checked')}}).filter(t=>t.top>-50 && t.top<innerHeight+50 && t.w>0)"""

JS_FIND_SCROLLER = """() => { const c=[...document.querySelectorAll('*')].find(e=>e.scrollHeight>5e5&&e.clientHeight<4000&&e.clientHeight>200);
  window.__c=c; return c? [c.scrollHeight,c.clientHeight]:null }"""


class Photos:
    def __init__(self, page):
        self.p = page
        self.today = dt.date.today()

    def tiles(self):
        out = []
        for t in self.p.evaluate(JS_TILES):
            d = parse_label_date(t["label"], self.today)
            if d and not t["label"].startswith(("Выбрать все", "Select all")):
                t["date"] = d
                out.append(t)
        return out

    def scroll_to(self, y):
        self.p.evaluate("y => { window.__c.scrollTop = y }", y)
        self.p.wait_for_timeout(1300)

    def top(self):
        return self.p.evaluate("() => window.__c.scrollTop")

    def height(self):
        return self.p.evaluate("() => window.__c.scrollHeight")

    def tiles_near(self, y):
        """Scroll near y and return tiles; nudge upward (toward newer) if the area is not loaded yet."""
        for k in range(12):
            self.scroll_to(max(0, y - k * 400))
            ts = self.tiles()
            if ts:
                return ts
        return []

    def find_boundary_y(self, cutoff):
        """Binary search on scroll position: the position where dates cross `cutoff` (items newer first)."""
        lo, hi = 0, self.height()
        for _ in range(22):
            mid = (lo + hi) // 2
            ts = self.tiles_near(mid)
            if not ts:
                hi = mid
                continue
            oldest_visible = min(t["date"] for t in ts)
            newest_visible = max(t["date"] for t in ts)
            if newest_visible >= cutoff and oldest_visible >= cutoff:
                lo = mid          # all visible still too new -> go further down
            elif newest_visible < cutoff and oldest_visible < cutoff:
                hi = mid          # all visible already old enough -> go up
            else:
                return mid        # window straddles the cutoff
            if hi - lo < 300:
                break
        return (lo + hi) // 2


def real_click(page, tile, shift=False):
    # Hover first so the selection circle is shown, then click it with a real (trusted) mouse event.
    x = tile["left"] + 16
    y = tile["top"] + 16
    page.mouse.move(x, y)
    page.wait_for_timeout(150)
    if shift:
        page.keyboard.down("Shift")
    page.mouse.click(x, y)
    if shift:
        page.keyboard.up("Shift")
    page.wait_for_timeout(500)


def selected_count(page):
    t = page.evaluate("() => document.body.innerText")
    m = re.search(r"(?:Выбрано|Selected|Seleccionados?|Ausgewählt)\D{0,3}(\d[\d\s ,.]*)", t)
    return int(re.sub(r"\D", "", m.group(1))) if m else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--before", required=True, help="delete items taken BEFORE this date (YYYY-MM-DD)")
    ap.add_argument("--from", dest="from_", help="only items on/after this date (YYYY-MM-DD); default: the oldest item")
    ap.add_argument("--yes", action="store_true", help="really move to trash (otherwise dry run)")
    ap.add_argument("--profile", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".profile"),
                    help="browser profile folder (kept out of git); sign in to Google here once")
    ap.add_argument("--chrome", default=None, help="path to chrome.exe (default: Playwright's 'chrome' channel)")
    a = ap.parse_args()
    cutoff = dt.date.fromisoformat(a.before)
    start = dt.date.fromisoformat(a.from_) if a.from_ else None

    with sync_playwright() as pw:
        kw = dict(user_data_dir=a.profile, headless=False, viewport={"width": 1400, "height": 900},
                  ignore_default_args=["--enable-automation"], args=["--disable-blink-features=AutomationControlled"])
        if a.chrome:
            kw["executable_path"] = a.chrome
        else:
            kw["channel"] = "chrome"
        ctx = pw.chromium.launch_persistent_context(**kw)
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto("https://photos.google.com/")
        print("If Google asks you to sign in, do it in the opened window (only needed once).")
        for _ in range(600):
            try:
                if "photos.google.com" in page.url and page.evaluate(JS_FIND_SCROLLER):
                    break
            except Exception:
                pass  # page is navigating (e.g. during sign-in); keep waiting
            if _ % 20 == 19:
                print("waiting...", page.url[:80])
            page.wait_for_timeout(1000)
        else:
            sys.exit("Timed out waiting for the Google Photos timeline.")
        page.wait_for_timeout(3000)
        ph = Photos(page)

        # 1) anchor = the newest item older than the cutoff.
        #    Coarse binary search, then a careful linear scan downward from a safely-newer position.
        y = ph.find_boundary_y(cutoff)
        y = max(0, y - 4000)
        anchor = None
        for _ in range(60):
            ph.scroll_to(y)
            ts = sorted(ph.tiles(), key=lambda t: (t["top"], t["left"]))
            old = [t for t in ts if t["date"] < cutoff]
            if old:
                anchor = old[0]
                # everything listed before it must be on/after the cutoff
                if any(t["date"] < cutoff for t in ts[: ts.index(anchor)]):
                    sys.exit("Timeline order looks inconsistent near the cutoff; nothing selected.")
                break
            y += 500
        if not anchor:
            sys.exit("Could not locate the cutoff in the timeline; nothing selected.")
        print(f"First item to delete: {anchor['label']}")
        real_click(page, anchor)
        n_prev = selected_count(page)

        # 2) extend the selection downward (to older items) with real Shift+clicks, one screen-chunk at a time,
        #    so the anchor is never lost on a huge scroll.
        last_label, same = None, 0
        while True:
            ph.scroll_to(ph.top() + 2400)
            ts = ph.tiles()
            k = 0
            while not ts and k < 10:
                ph.scroll_to(max(0, ph.top() - 300)); ts = ph.tiles(); k += 1
            if not ts:
                break
            ts = sorted(ts, key=lambda t: (t["top"], t["left"]))
            if start is not None:
                ts = [t for t in ts if t["date"] >= start]
                if not ts:
                    break
            tgt = ts[-1]
            if tgt["label"] == last_label:
                same += 1
                if same >= 3:
                    break  # reached the end of the library
            else:
                same = 0
            last_label = tgt["label"]
            real_click(page, tgt, shift=True)
            if start is not None and tgt["date"] <= start:
                break
        last = tgt
        print(f"Range end: {last['label']}")
        page.wait_for_timeout(1500)
        n = selected_count(page)
        print(f"\nSelected: {n} items (from {last['label']}  to  {anchor['label']})")
        if n <= 1:
            sys.exit("Range selection did not work (selected <=1). Nothing deleted.")
        if not a.yes:
            print("Dry run: nothing deleted. Re-run with --yes to move them to the trash.")
            page.keyboard.press("Escape")
            ctx.close()
            return
        if input(f"Type DELETE to move {n} items to the trash: ").strip() != "DELETE":
            print("Cancelled.")
            ctx.close()
            return
        page.locator('button[aria-label="В корзину"], button[aria-label="Move to trash"], button[aria-label="Delete"]').first.click()
        for _ in range(2):  # Google shows one or two confirmation dialogs
            page.wait_for_timeout(1500)
            btns = page.locator('[role=dialog] button, [role=alertdialog] button')
            if btns.count():
                btns.last.click()
        page.wait_for_timeout(5000)
        print("Done. Items are in Google's trash (restorable from the trash for up to 60 days).")
        ctx.close()


if __name__ == "__main__":
    main()
