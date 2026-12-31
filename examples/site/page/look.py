import sys, asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch()
        for w, h, times in ((1440, 900, (0.0, 2.6, 9.5)), (390, 844, (0.0, 2.6, 9.5))):
            c = await br.new_context(viewport={"width": w, "height": h}, device_scale_factor=2 if w < 500 else 1); page = await c.new_page()
            page.on("console", lambda m: print(m.type, m.text[:200])); page.on("pageerror", lambda e: print("ERROR", e))
            await page.add_init_script("new PerformanceObserver(l => { const e = l.getEntries().at(-1); window.lcp = [Math.round(e.startTime), e.element?.tagName, e.size]; }).observe({ type: 'largest-contentful-paint', buffered: true });")
            await page.goto("http://localhost:8919/"); last = 0
            for i, t in enumerate(times):
                await page.wait_for_timeout(int((t - last) * 1000) + 250); last = t
                await page.screenshot(path=f"out/v/look-{w}-{i}.png")
            print(w, await page.evaluate("[document.documentElement.scrollWidth - innerWidth, window.lcp, document.querySelector('video')?.currentTime, performance.getEntriesByType('resource').map(r => r.name.split('/').pop() + ' ' + r.transferSize).join(', ')]"))
        await br.close()
asyncio.run(main())
