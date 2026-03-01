import asyncio
from playwright.async_api import async_playwright

SEEDS = [16,17,18,19,20,21,22,23,24,25]
BASE_URL = "https://sanand0.github.io/tdsdata/js_table/?seed="

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        grand_total = 0

        for seed in SEEDS:
            url = f"{BASE_URL}{seed}"
            await page.goto(url)
            await page.wait_for_selector("table")

            texts = await page.locator("table td").all_inner_texts()
            page_sum = sum(int(t.strip()) for t in texts if t.strip().isdigit())

            print(f"Seed {seed}: sum = {page_sum}")
            grand_total += page_sum

        print(f"\nGRAND TOTAL: {grand_total}")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
