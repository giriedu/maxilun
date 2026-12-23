// node probe-feedback.cjs <loopback-or-file-url> <css-selector> [--motion] [--toggle]
// Use only disposable fixtures. Screenshots stay in memory and never include form values.
const { fileURLToPath } = require('node:url')
const checkPasswordToggle = require('./check-password-toggle.cjs')

function localTarget(raw) {
  const url = new URL(raw)
  if (url.protocol === 'file:' && !url.host && !/^[\\/]{2}/.test(fileURLToPath(url))) return url
  if (['http:', 'https:'].includes(url.protocol) && !url.username && !url.password &&
      ['localhost', '127.0.0.1', '[::1]'].includes(url.hostname)) return url
  throw new Error('Use a local file or loopback fixture URL without credentials')
}

async function loadFixture(context, page, url) {
  let loading = true
  await context.routeWebSocket('**/*', socket => socket.close())
  await context.route('**/*', async route => {
    const request = route.request()
    const target = new URL(request.url())
    if (!loading || request.method() !== 'GET' || target.origin !== url.origin ||
        target.protocol !== url.protocol || target.username || target.password) return route.abort()
    if (target.protocol === 'file:') {
      return target.host || !target.href.startsWith(new URL('.', url).href) ? route.abort() : route.continue()
    }
    // Never follow an unchecked redirect on the browser's behalf.
    try {
      const response = await route.fetch({ maxRedirects: 0, timeout: 5000 })
      const redirect = response.headers().location
      if (redirect && localTarget(new URL(redirect, target)).origin !== url.origin) return route.abort()
      await route.fulfill({ response })
    } catch {
      await route.abort().catch(() => {})
    }
  })
  await context.addInitScript(() => {
    document.addEventListener('submit', event => event.preventDefault(), true)
  })
  const response = await page.goto(url.href, { timeout: 10000 })
  if (response && !response.ok()) throw new Error('Fixture failed to load')
  await page.evaluate(() => document.fonts.ready)
  loading = false
  await context.setOffline(true)
}

// Sample the control subtree during the gesture. Ignore ambient and infinite effects.
function observeMotion(control) {
  const initial = new Set(control.getAnimations({ subtree: true }))
  const properties = new Set()
  const sample = () => {
    for (const animation of control.getAnimations({ subtree: true })) {
      if (initial.has(animation) || animation.playState !== 'running') continue
      const effect = animation.effect
      const timing = effect.getComputedTiming()
      if (!Number.isFinite(timing.activeDuration) || timing.activeDuration < 8 || timing.progress == null) continue
      if (!effect.target?.checkVisibility({ visibilityProperty: true, opacityProperty: true })) continue
      const frames = effect.getKeyframes()
      for (const key of Object.keys(frames[0] || {})) {
        if (['offset', 'computedOffset', 'easing', 'composite'].includes(key)) continue
        if (frames.some(frame => frame[key] !== frames[0][key])) properties.add(key)
      }
    }
    token = requestAnimationFrame(sample)
  }
  let token = requestAnimationFrame(sample)
  return () => { cancelAnimationFrame(token); return [...properties] }
}

async function exercise(browser, url, selector, options, mode, width) {
  const touch = width === 360
  const run = { mode, width, input: touch ? 'touch' : 'keyboard', ok: false }
  const context = await browser.newContext({
    viewport: { width, height: 800 }, reducedMotion: mode, hasTouch: touch,
    serviceWorkers: 'block', acceptDownloads: false
  })
  try {
    const page = await context.newPage()
    page.setDefaultTimeout(3000)
    try {
      await loadFixture(context, page, url)
    } catch {
      run.unavailable = true
      throw new Error('Local fixture unavailable or navigation blocked')
    }
    const control = page.locator('css=' + selector)
    await control.waitFor({ state: 'visible' })
    if (!await control.evaluate(el => el instanceof HTMLButtonElement &&
      (el.type === 'button' || !el.form) && !el.matches(':disabled, [aria-disabled=true]') &&
      !el.closest('a[href]') && !el.hasAttribute('formaction'))) throw new Error('Expected a non-submit button')
    // Retain the same field when its type changes from password to text.
    const field = options.toggle && await page.locator('input[type=password]').elementHandle()
    if (options.toggle) await checkPasswordToggle(field, control)
    await control.scrollIntoViewIfNeeded()
    await page.mouse.move(width - 1, 799)
    await control.focus()
    await page.waitForTimeout(250)
    const clip = await control.boundingBox()
    const point = { x: clip.x + clip.width / 2, y: clip.y + clip.height / 2 }
    if (!await control.evaluate((el, p) => el.contains(document.elementFromPoint(p.x, p.y)), point))
      throw new Error('Control obscured')
    const capture = () => page.screenshot({ clip })
    const baseline = await capture()
    if (!baseline.equals(await capture())) throw new Error('Unstable baseline')
    const stop = await control.evaluateHandle(observeMotion)
    const session = touch && await context.newCDPSession(page)
    if (touch) await session.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [point] })
    else await page.keyboard.down('Space')
    await page.waitForTimeout(100)
    const held = await capture()
    if (touch) await session.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] })
    else await page.keyboard.up('Space')
    await page.waitForTimeout(300)
    const settled = await capture()
    run.properties = await stop.evaluate(finish => finish())
    run.motion = run.properties.length > 0
    run.press = !baseline.equals(held)
    run.release = !baseline.equals(settled)
    run.feedback = run.press || run.release
    if (options.toggle && (!run.release || await field.getAttribute('type') !== 'text'))
      throw new Error('Toggle failed to reveal')
    if (!run.feedback) throw new Error('No visible control feedback')
    if (options.motion && mode === 'no-preference' && !run.motion) throw new Error('Missing control motion')
    if (mode === 'reduce' && run.properties.some(key =>
      /^(transform|translate|scale|rotate|offset|width|height|top|left|bottom|right)/i.test(key)))
      throw new Error('Spatial motion still active under reduced motion')
    run.ok = true
  } catch (error) {
    run.error = error.message.split('\n')[0]
  } finally {
    await context.close()
  }
  return run
}

async function main([raw, selector, ...flags]) {
  const url = localTarget(raw)
  if (!selector || flags.some(flag => !['--motion', '--toggle'].includes(flag)))
    throw new Error('Expected URL, CSS selector and optional --motion or --toggle')
  const options = { motion: flags.includes('--motion'), toggle: flags.includes('--toggle') }
  const shared = require('node:path').join(require('node:os').homedir(), '.maxilun', 'browser')
  const { chromium } = require(require.resolve('playwright', { paths: [shared, __dirname, process.cwd()] }))
  const installed = require('node:fs').existsSync(chromium.executablePath())
  const channel = process.env.MAXILUN_BROWSER_CHANNEL || (installed ? undefined : 'chrome')
  const browser = await chromium.launch({ channel })
  const runs = []
  try {
    for (const width of [360, 1440]) {
      for (const mode of ['no-preference', 'reduce']) {
        runs.push(await exercise(browser, url, selector, options, mode, width))
      }
    }
  } finally {
    await browser.close()
  }
  const ok = runs.every(run => run.ok)
  console.log(JSON.stringify({ ok, runs }))
  process.exitCode = ok ? 0 : runs.some(run => run.unavailable) ? 2 : 1
}

main(process.argv.slice(2)).catch(error => {
  console.log(JSON.stringify({ ok: false, runs: [], error: error.message.split('\n')[0] }))
  process.exitCode = 2
})
