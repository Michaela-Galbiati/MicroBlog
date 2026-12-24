"""Exercise the built MicroBlog prototype in Chromium."""
import os
from playwright.sync_api import sync_playwright, expect
base = os.getenv("BASE_URL", "http://localhost:8000").rstrip("/")
options = {}
if os.getenv("CHROMIUM_PATH"):
    options["executable_path"] = os.environ["CHROMIUM_PATH"]
with sync_playwright() as p:
    browser = p.chromium.launch(**options)
    page = browser.new_page(viewport={"width":1280,"height":800}, reduced_motion="reduce")
    errors, requests = [], []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("request", lambda r: requests.append(r.url))
    page.goto(base)
    expect(page.get_by_role("heading",level=1)).to_be_visible()
    expect(page.locator(".notice")).to_contain_text("não artigos médicos revisados")
    expect(page.locator(".card:visible")).to_have_count(5)
    expect(page.locator("img, video, audio, form, iframe")).to_have_count(0)
    page.locator("#category").select_option("mente")
    expect(page.locator(".card:visible")).to_have_count(2)
    page.locator("#query").fill("probioticos")
    expect(page.locator(".card:visible")).to_have_count(1)
    expect(page.get_by_role("heading",name="Probióticos")).to_be_visible()
    summary = page.locator(".card:visible summary")
    summary.focus()
    summary.press("Enter")
    expect(page.locator(".card:visible details")).to_have_attribute("open","")
    page.get_by_role("button",name="Marcar pauta: Probióticos").click()
    expect(page.get_by_role("button",name="Desmarcar pauta: Probióticos")).to_have_attribute("aria-pressed","true")
    page.locator("#query").fill("vacinas")
    expect(page.locator(".card:visible")).to_have_count(0)
    expect(page.locator("#result")).to_contain_text("Nenhuma")
    page.locator("#category").select_option("all")
    expect(page.locator(".card:visible")).to_have_count(1)
    page.locator("#query").fill("")
    page.locator("#saved-filter").click()
    expect(page.locator(".card:visible")).to_have_count(1)
    page.get_by_role("button",name="Desmarcar pauta: Probióticos").click()
    expect(page.locator(".card:visible")).to_have_count(0)
    expect(page.locator("#saved-filter")).to_be_focused()
    page.locator("#saved-filter").click()
    expect(page.locator(".card:visible")).to_have_count(5)
    page.get_by_role("button",name="Marcar pauta: Vacinas").click()
    page.reload()
    expect(page.locator("#saved-filter")).to_have_text("Marcadas (0)")
    for anchor in ("pautas","sobre"):
        page.locator(f"nav a[href='#{anchor}']").click()
        expect(page).to_have_url(f"{base}/#{anchor}")
    if os.getenv("SCREENSHOT_DIR"):
        page.screenshot(path=os.path.join(os.environ["SCREENSHOT_DIR"],"desktop.png"),full_page=True)
    for width in (375,768):
        page.set_viewport_size({"width":width,"height":812})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.set_viewport_size({"width":375,"height":812})
    if os.getenv("SCREENSHOT_DIR"):
        page.screenshot(path=os.path.join(os.environ["SCREENSHOT_DIR"],"mobile.png"),full_page=True)
    assert all(r.startswith(base + "/") for r in requests), requests
    assert not errors, errors
    browser.close()
print("Desktop, mobile, search, category, disclosures, marks and local-only demo: OK")
