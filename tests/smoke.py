"""Exercise real routes, accessible image modal, filters, responsive layout and asset boundaries."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

base=os.getenv("BASE_URL","http://localhost:8000").rstrip("/")
root=Path(__file__).resolve().parents[1]
routes=["/"+str(f.parent.relative_to(root/"dist")).strip(".")+"/" for f in (root/"dist").rglob("index.html")]
routes=["/" if r=="//" else r for r in routes]
options={}
if os.getenv("CHROMIUM_PATH"):options["executable_path"]=os.environ["CHROMIUM_PATH"]
with sync_playwright() as p:
 browser=p.chromium.launch(**options)
 page=browser.new_page(viewport={"width":1280,"height":800},reduced_motion="reduce")
 errors=[];requests=[]
 page.on("pageerror",lambda e:errors.append(str(e)))
 page.on("request",lambda r:requests.append(r.url))
 page.goto(base+"/")
 expect(page.get_by_role("heading",level=1)).to_contain_text("Um universo")
 expect(page.get_by_role("link",name="Explorar artigos")).to_be_visible()
 page.get_by_role("link",name="Explorar artigos").click()
 expect(page.locator(".card:visible")).to_have_count(18)
 page.locator("#category").select_option("arqueias")
 expect(page.locator(".card:visible")).to_have_count(2)
 page.locator("#query").fill("carbono")
 expect(page.locator(".card:visible")).to_have_count(1)
 page.reload()
 expect(page.locator(".card:visible")).to_have_count(1)
 page.locator("#clear").click()
 expect(page.locator(".card:visible")).to_have_count(18)
 page.locator("#query").fill("sem resultado xyz")
 expect(page.locator("#empty")).to_be_visible()
 page.locator("#clear").click()
 page.goto(base+"/galeria/")
 expect(page.locator(".photo-zoom")).to_have_count(5)
 for button in page.locator(".photo-zoom").all():
  button.click()
  expect(page.locator("dialog")).to_be_visible()
  page.wait_for_function("document.querySelector('#large-image').complete && document.querySelector('#large-image').naturalWidth > 0")
  expect(page.locator("#image-credit")).to_contain_text("Wikimedia" if "Diatomáceas" not in (page.locator("#image-title").inner_text()) else "NOAA")
  page.keyboard.press("Escape")
  expect(page.locator("dialog")).not_to_be_visible()
  expect(button).to_be_focused()
 page.goto(base+"/artigos/fitoplancton/")
 expect(page.get_by_role("heading",level=1)).to_contain_text("Fitoplâncton")
 expect(page.get_by_role("link",name="NOAA — What are phytoplankton? ↗")).to_be_visible()
 page.locator(".photo-zoom").click()
 page.get_by_role("button",name="Fechar imagem").click()
 expect(page.locator("dialog")).not_to_be_visible()
 for width in (1280,768,375,320):
  page.set_viewport_size({"width":width,"height":850})
  for route in routes:
   response=page.goto(base+route)
   assert response.ok,(route,width)
   assert page.locator("h1").count()==1,route
   assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"),(width,route)
   assert page.locator("audio,video,iframe,form").count()==0
   assert not page.get_by_role("button",name="Marcar pauta").count()
   assert page.locator("a[href]").count()>5
  if width<=700:
   page.goto(base+"/")
   page.locator(".mg-menu-open").click()
   drawer=page.locator("#mg-menu-layer")
   expect(drawer).to_be_visible()
   expect(drawer.get_by_role("button",name="Fechar menu")).to_be_focused()
   assert drawer.evaluate("el=>el.matches(':modal')")
   page.keyboard.press("Escape")
   expect(drawer).not_to_be_visible()
   expect(page.locator(".mg-menu-open")).to_be_focused()
   page.locator(".mg-menu-open").click()
   drawer.get_by_role("link",name="Galeria").click()
   expect(page.get_by_role("heading",level=1)).to_have_text("Sob o microscópio")
 page.goto(base+"/artigos/fitoplancton/")
 page.evaluate("scrollTo(0,document.body.scrollHeight)")
 page.wait_for_function("document.querySelector('.read-progress').style.transform === 'scaleX(1)'")
 assert not errors,errors
 assert all(r.startswith(base+"/") for r in requests),requests
 browser.close()
print(f"{len(routes)} rotas × 4 larguras, 18 artigos, busca, navegação, 5 modais e referências: OK")
