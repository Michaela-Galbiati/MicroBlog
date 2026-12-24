"""Verify standalone editorial pages, session state, navigation and no external assets."""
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
    page.goto(base + "/")
    expect(page.get_by_role("heading",level=1)).to_contain_text("Ciência no")
    expect(page.get_by_role("link",name="Início", exact=True)).to_have_attribute("aria-current","page")
    page.get_by_role("link",name="Explorar pautas",exact=True).click()
    expect(page).to_have_url(base+"/pautas/")
    expect(page.locator(".card:visible")).to_have_count(5)
    page.goto(base + "/pautas/#prevencao")
    expect(page.locator("#category")).to_have_value("prevencao")
    expect(page.locator(".card:visible")).to_have_count(2)
    page.locator("#category").select_option("mente")
    page.locator("#query").fill("probioticos")
    expect(page.locator(".card:visible")).to_have_count(1)
    page.get_by_role("link",name="Ler pauta: Probióticos").click()
    expect(page).to_have_url(base+"/pautas/probioticos/")
    expect(page.get_by_role("heading",level=1)).to_have_text("Probióticos")
    expect(page.get_by_role("heading",name="Como organizar a pauta")).to_be_visible()
    page.get_by_role("button",name="Marcar pauta: Probióticos").click()
    expect(page.get_by_role("button",name="Desmarcar pauta: Probióticos")).to_have_attribute("aria-pressed","true")
    page.go_back()
    expect(page).to_have_url(base+"/pautas/")
    expect(page.locator("#query")).to_have_value("probioticos")
    expect(page.locator("#category")).to_have_value("mente")
    expect(page.locator(".card:visible")).to_have_count(1)
    page.go_forward()
    expect(page.get_by_role("button",name="Desmarcar pauta: Probióticos")).to_have_attribute("aria-pressed","true")
    page.get_by_role("link",name="Marcadas",exact=True).click()
    expect(page).to_have_url(base+"/marcadas/")
    expect(page.locator(".card:visible")).to_have_count(1)
    page.reload()
    expect(page.get_by_role("button",name="Desmarcar pauta: Probióticos")).to_be_visible()
    page.get_by_role("button",name="Desmarcar pauta: Probióticos").focus()
    page.get_by_role("button",name="Desmarcar pauta: Probióticos").press("Enter")
    expect(page.get_by_role("heading",name="Nenhuma pauta marcada")).to_be_visible()
    expect(page.locator(".empty a")).to_be_focused()
    page.goto(base + "/pautas/")
    page.locator("#clear").click()
    expect(page.locator(".card:visible")).to_have_count(5)
    page.locator("#query").fill("não existente")
    expect(page.locator("#result")).to_contain_text("Nenhuma")
    page.locator("#clear").click()
    routes = [("/", "Ciência no"),("/pautas/","Pautas editoriais"),("/pautas/probioticos/","Probióticos"),
        ("/pautas/vacinas/","Vacinas"),("/pautas/higiene-das-maos/","Higiene das mãos"),("/pautas/burnout/","Burnout"),
        ("/pautas/antibioticos/","Antibióticos"),("/marcadas/","Pautas marcadas"),("/sobre/","Uma experiência de leitura.")]
    for width in (1280,375,768):
        page.set_viewport_size({"width":width,"height":812})
        for route,title in routes:
            response = page.goto(base+route)
            assert response.ok, route
            expect(page.get_by_role("heading",level=1)).to_contain_text(title)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (width,route)
            expect(page.locator("img,video,audio,form,iframe")).to_have_count(0)
            if os.getenv("SCREENSHOT_DIR") and width in (1280,375) and route in ("/","/pautas/","/pautas/probioticos/"):
                page.screenshot(path=os.path.join(os.environ["SCREENSHOT_DIR"],f"{width}-{route.strip('/').replace('/','-') or 'home'}.png"),full_page=True)
    assert all(r.startswith(base+"/") for r in requests), requests
    assert not errors, errors
    browser.close()
print("9 standalone pages, deep links, back/forward, session marks and filters, keyboard, desktop/mobile, no external assets: OK")
