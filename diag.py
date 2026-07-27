import asyncio, os
from playwright.async_api import async_playwright
ROOT="/home/user/The-Dental-Point"
PAGES=["index.html","about.html","services.html","gallery.html","faq.html","contact.html"]

JS = """() => {
  const vw = document.documentElement.clientWidth;
  const out = [];
  document.querySelectorAll('*').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width === 0 && r.height === 0) return;
    const right = r.right + window.scrollX;
    const left = r.left + window.scrollX;
    if (right > vw + 2 || left < -2) {
      out.push({
        tag: el.tagName.toLowerCase(),
        cls: (el.className && el.className.baseVal !== undefined ? el.className.baseVal : el.className || '').toString().slice(0,60),
        id: el.id,
        left: Math.round(left), right: Math.round(right), w: Math.round(r.width)
      });
    }
  });
  return { vw, scrollW: document.documentElement.scrollWidth, bodyScrollW: document.body.scrollWidth, offenders: out.slice(0,25) };
}"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for vw,tag in [(1440,'desk'),(1024,'tab'),(390,'mob')]:
            ctx = await b.new_context(viewport={"width":vw,"height":900})
            pg = await ctx.new_page()
            for name in PAGES:
                await pg.goto(f"file://{ROOT}/{name}", wait_until="load")
                await pg.wait_for_timeout(3000)
                r = await pg.evaluate(JS)
                if r["scrollW"] > r["vw"] + 2:
                    print(f"--- {name} @{tag} vw={r['vw']} scrollW={r['scrollW']}")
                    for o in r["offenders"][:10]:
                        print("   ", o)
                else:
                    print(f"{name} @{tag} OK ({r['scrollW']})")
            await ctx.close()
        await b.close()
asyncio.run(main())
