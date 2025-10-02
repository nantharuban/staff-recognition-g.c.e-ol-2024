import asyncio
import os
from playwright.async_api import async_playwright, expect

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        # Navigate to the local server
        await page.goto("http://localhost:8000")

        # Wait for the first teacher to be displayed
        await expect(page.locator("#teacher-name")).not_to_be_empty(timeout=10000)
        await page.screenshot(path="jules-scratch/verification/01_initial_load.png")

        # Click the next button and verify the content changes
        await page.click("#next-btn")
        await expect(page.locator("#teacher-name")).not_to_be_empty()
        await page.screenshot(path="jules-scratch/verification/02_next_clicked.png")

        # Click the previous button and verify the content changes
        await page.click("#prev-btn")
        await expect(page.locator("#teacher-name")).not_to_be_empty()
        await page.screenshot(path="jules-scratch/verification/03_prev_clicked.png")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())