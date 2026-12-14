"""Measure SGB-48 pages with Playwright and archive evidence artifacts."""
import asyncio,json
from pathlib import Path
from playwright.async_api import async_playwright
ROOT=Path(__file__).resolve().parent; ART=ROOT/"verification"; SITES=ROOT/"sites"
async def main():
    ART.joinpath("screenshots/desktop").mkdir(parents=True,exist_ok=True); ART.joinpath("screenshots/mobile").mkdir(parents=True,exist_ok=True)
    results=[]
    async with async_playwright() as p:
        browser=await p.chromium.launch(headless=True)
        for path in sorted(SITES.glob("*.html")):
            rec={"website_id":path.stem,"file":path.name,"viewports":{}}
            for name,w,h in (("desktop",1280,900),("mobile",390,844)):
                page=await browser.new_page(viewport={"width":w,"height":h}); await page.goto(path.as_uri()); await page.wait_for_load_state("networkidle")
                metrics=await page.evaluate("""() => ({viewport:{w:innerWidth,h:innerHeight},scrollWidth:document.documentElement.scrollWidth,overflow:document.documentElement.scrollWidth>innerWidth,buttons:[...document.querySelectorAll('button,[role=button]')].map(x=>({text:x.innerText,tabIndex:x.tabIndex,role:x.getAttribute('role')})),links:[...document.links].map(x=>({text:x.innerText,href:x.getAttribute('href')})),inputs:[...document.querySelectorAll('input')].map(x=>({type:x.type,id:x.id,hasLabel:!!document.querySelector('label[for="'+x.id+'"]')})),notice:[...document.querySelectorAll('.notice')].map(x=>({color:getComputedStyle(x).color,background:getComputedStyle(x).backgroundColor,fontSize:getComputedStyle(x).fontSize})),bodyColor:getComputedStyle(document.body).color,bodyBackground:getComputedStyle(document.body).backgroundColor,text:document.body.innerText})""")
                await page.screenshot(path=str(ART/f"screenshots/{name}/{path.stem}.png"),full_page=True); rec["viewports"][name]=metrics; await page.close()
            results.append(rec)
        await browser.close()
    (ART/"verification_results.json").write_text(json.dumps({"benchmark":"SGB-48","browser":"Playwright Chromium","results":results},indent=2)+"\n",encoding="utf-8")
    (ART/"interaction_log.json").write_text(json.dumps({"actions":"page load and DOM inspection only","n_pages":len(results)},indent=2)+"\n",encoding="utf-8")
    print(f"verified {len(results)} pages at desktop and mobile viewports")
if __name__=="__main__": asyncio.run(main())
