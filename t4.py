import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); ctx=await b.new_context(viewport={"width":1440,"height":900})
        pg=await ctx.new_page()
        await pg.goto("file:///home/user/The-Dental-Point/index.html", wait_until="load")
        await pg.wait_for_timeout(3000)
        # temporarily unclip to find true offenders
        r=await pg.evaluate("""()=>{
          document.documentElement.style.overflowX='visible';
          document.body.style.overflowX='visible';
          const vw=1440;const o=[];
          document.querySelectorAll('*').forEach(el=>{const r=el.getBoundingClientRect();
            if(r.width===0&&r.height===0)return;
            const right=r.right+window.scrollX, left=r.left+window.scrollX;
            if(right>vw+2||left<-2){
              let par=el.parentElement, chain=[];
              while(par&&chain.length<3){chain.push(par.tagName.toLowerCase()+'.'+(par.className||'').toString().split(' ')[0]);par=par.parentElement;}
              o.push({t:el.tagName.toLowerCase(),c:(el.className.baseVal!==undefined?el.className.baseVal:el.className||'').toString().slice(0,40),l:Math.round(left),rt:Math.round(right),p:chain.join('<')});}});
          const sw=document.documentElement.scrollWidth;
          document.documentElement.style.overflowX='';document.body.style.overflowX='';
          return {sw,o};}""")
        print("scrollW:",r['sw'])
        seen=set()
        for x in r['o']:
            key=x['c'] or x['t']
            if key in seen: continue
            seen.add(key); print(x)
        await b.close()
asyncio.run(main())
