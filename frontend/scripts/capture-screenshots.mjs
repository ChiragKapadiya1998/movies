/**
 * Capture assignment screenshots and optional demo video from local dev servers.
 * Requires: frontend at http://localhost:5173, backend at http://localhost:8000
 */
import { chromium } from 'playwright'
import { mkdir } from 'node:fs/promises'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const ROOT = path.join(__dirname, '..', '..')
const OUT_DIR = path.join(ROOT, 'docs', 'screenshots')
const BASE = 'http://localhost:5173'

const pages = [
  { name: 'home', url: `${BASE}/`, wait: '.grid-movies' },
  { name: 'movie-detail', url: `${BASE}/movies/m_shawshank`, wait: '.detail-hero' },
  { name: 'person-network', url: `${BASE}/people/p_tom_hanks`, wait: '.detail-hero' },
  { name: 'explore', url: `${BASE}/explore?from=p_tom_hanks`, wait: '.explore-form' },
  { name: 'recommendations', url: `${BASE}/recommendations`, wait: '.movie-picker' },
]

async function captureScreenshots(browser) {
  await mkdir(OUT_DIR, { recursive: true })
  const context = await browser.newContext({ viewport: { width: 1280, height: 800 } })

  for (const page of pages) {
    const tab = await context.newPage()
    await tab.goto(page.url, { waitUntil: 'networkidle' })
    try {
      await tab.waitForSelector(page.wait, { timeout: 15000 })
    } catch {
      await tab.waitForTimeout(2000)
    }
    if (page.name === 'person-network') {
      const btn = tab.locator('button:has-text("Show co-star network")')
      if (await btn.count()) {
        await btn.click()
        await tab.waitForTimeout(1500)
      }
    }
    if (page.name === 'explore') {
      await tab.selectOption('select >> nth=1', { index: 2 }).catch(() => {})
      await tab.click('button:has-text("Find shortest path")').catch(() => {})
      await tab.waitForTimeout(2000)
    }
    if (page.name === 'recommendations') {
      const chips = tab.locator('.movie-picker-item')
      const count = await chips.count()
      for (let i = 0; i < Math.min(2, count); i++) {
        await chips.nth(i).click()
      }
      await tab.click('button:has-text("Get recommendations")').catch(() => {})
      await tab.waitForTimeout(2000)
    }
    await tab.screenshot({ path: path.join(OUT_DIR, `${page.name}.png`), fullPage: true })
    console.log(`Saved ${page.name}.png`)
    await tab.close()
  }
  await context.close()
}

async function captureVideo(browser) {
  const videoDir = path.join(ROOT, 'docs', 'demo')
  await mkdir(videoDir, { recursive: true })
  const context = await browser.newContext({
    viewport: { width: 1280, height: 800 },
    recordVideo: { dir: videoDir, size: { width: 1280, height: 800 } },
  })
  const tab = await context.newPage()

  await tab.goto(`${BASE}/`, { waitUntil: 'networkidle' })
  await tab.waitForTimeout(1500)
  await tab.fill('input[type="search"]', 'Tom')
  await tab.waitForTimeout(1200)
  await tab.keyboard.press('Escape')
  await tab.goto(`${BASE}/movies/m_shawshank`, { waitUntil: 'networkidle' })
  await tab.waitForTimeout(1500)
  await tab.goto(`${BASE}/people/p_tom_hanks`, { waitUntil: 'networkidle' })
  const networkBtn = tab.locator('button:has-text("Show co-star network")')
  if (await networkBtn.count()) await networkBtn.click()
  await tab.waitForTimeout(1500)
  await tab.goto(`${BASE}/explore?from=p_tom_hanks`, { waitUntil: 'networkidle' })
  await tab.selectOption('select >> nth=1', { index: 2 }).catch(() => {})
  await tab.click('button:has-text("Find shortest path")').catch(() => {})
  await tab.waitForTimeout(2000)
  await tab.goto(`${BASE}/recommendations`, { waitUntil: 'networkidle' })
  const chips = tab.locator('.movie-picker-item')
  if (await chips.count()) {
    await chips.nth(0).click()
    await chips.nth(1).click()
  }
  await tab.click('button:has-text("Get recommendations")').catch(() => {})
  await tab.waitForTimeout(2000)

  await tab.close()
  await context.close()

  const { readdir, rename } = await import('node:fs/promises')
  const files = await readdir(videoDir)
  const webm = files.find((f) => f.endsWith('.webm'))
  if (webm) {
    const dest = path.join(videoDir, 'walkthrough.webm')
    await rename(path.join(videoDir, webm), dest)
    console.log('Saved demo/walkthrough.webm')
  }
}

const recordVideo = process.argv.includes('--video')
const browser = await chromium.launch({ headless: true })
try {
  await captureScreenshots(browser)
  if (recordVideo) await captureVideo(browser)
} finally {
  await browser.close()
}
