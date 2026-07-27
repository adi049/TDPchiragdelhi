import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        ctx=await b.new_context(viewport={"width":390,"height":844})
        pg=await ctx.new_page()
        await pg.goto("file:///home/user/The-Dental-Point/index.html", wait_until="load")
        await pg.wait_for_timeout(4000)
        await pg.screenshot(path="/home/user/shots/q_mob.png")
        # open drawer
        await pg.click("#burger"); await pg.wait_for_timeout(1200)
        await pg.screenshot(path="/home/user/shots/q_drawer.png")
        await b.close()
asyncio.run(main())
