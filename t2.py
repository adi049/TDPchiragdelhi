import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={"width":1440,"height":900})
        pg=await ctx.new_page()
        await pg.goto("file:///home/user/The-Dental-Point/index.html", wait_until="load")
        await pg.wait_for_timeout(3000)
        r=await pg.evaluate("""()=>{window.scrollTo(500,0);const x=window.scrollX;window.scrollTo(0,0);
        return {canScrollX:x, docScrollW:document.documentElement.scrollWidth, clientW:document.documentElement.clientWidth,
        bodyOF:getComputedStyle(document.body).overflowX, htmlOF:getComputedStyle(document.documentElement).overflowX};}""")
        print(r)
        await b.close()
asyncio.run(main())
