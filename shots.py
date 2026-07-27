import asyncio, os
from playwright.async_api import async_playwright
ROOT="/home/user/The-Dental-Point"; OUT="/home/user/shots"; os.makedirs(OUT,exist_ok=True)
PAGES=["index.html","about.html","services.html","gallery.html","faq.html","contact.html"]
async def main():
    errors=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        for vw,vh,tag in [(1440,900,"desk"),(390,844,"mob")]:
            ctx=await b.new_context(viewport={"width":vw,"height":vh})
            pg=await ctx.new_page()
            pg.on("console", lambda m: errors.append(f"[{m.type}] {m.text}") if m.type=="error" else None)
            pg.on("pageerror", lambda e: errors.append(f"[pageerror] {e}"))
            for name in PAGES:
                await pg.goto(f"file://{ROOT}/{name}", wait_until="load")
                await pg.wait_for_timeout(3500)
                base=f"{OUT}/{name.replace('.html','')}_{tag}"
                await pg.screenshot(path=base+"_top.png")
                h=await pg.evaluate("document.documentElement.scrollHeight")
                y=0
                while y < h:
                    await pg.evaluate(f"window.scrollTo(0,{y})")
                    await pg.wait_for_timeout(320)
                    y += int(vh*0.7)
                await pg.evaluate("window.scrollTo(0,0)")
                await pg.wait_for_timeout(1200)
                await pg.screenshot(path=base+"_full.png", full_page=True)
            await ctx.close()
        await b.close()
    print("\n".join(dict.fromkeys(errors)) or "NO JS ERRORS")
asyncio.run(main())
