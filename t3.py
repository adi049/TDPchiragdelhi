import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={"width":1440,"height":11563})
        pg=await ctx.new_page()
        await pg.goto("file:///home/user/The-Dental-Point/index.html", wait_until="load")
        await pg.wait_for_timeout(3500)
        r=await pg.evaluate("""()=>{const vw=document.documentElement.clientWidth;const o=[];
        document.querySelectorAll('*').forEach(el=>{const r=el.getBoundingClientRect();
        if(r.width===0&&r.height===0)return; if(r.right>vw+2||r.left<-2)
        o.push({t:el.tagName.toLowerCase(),c:(el.className.baseVal!==undefined?el.className.baseVal:el.className||'').toString().slice(0,50),l:Math.round(r.left),rt:Math.round(r.right)});});
        return {vw,sw:document.documentElement.scrollWidth,o:o.slice(0,12)};}""")
        print(r['vw'], r['sw'])
        for x in r['o']: print(x)
        await b.close()
asyncio.run(main())
