// Run with Playwright installed and MAXILUN_BROWSER_CHANNEL=chrome for system Chrome.
const assert = require('node:assert/strict')
const http = require('node:http')
const path = require('node:path')
const { spawn } = require('node:child_process')
const probe = path.resolve(__dirname, '../skills/maxilun-craft/scripts/probe-feedback.cjs')

function run(url, ...flags) {
  return new Promise((resolve, reject) => {
    const child = spawn(process.execPath, [probe, url, '#toggle', ...flags], {
      stdio: ['ignore', 'pipe', 'inherit'], windowsHide: true, timeout: 45000
    })
    let output = ''
    child.stdout.on('data', chunk => { output += chunk })
    child.on('error', reject)
    child.on('close', code => {
      try { resolve({ code, ...JSON.parse(output) }) } catch (error) { reject(error) }
    })
  })
}

async function test() {
  let unexpectedRequests = 0
  const server = http.createServer((req, res) => {
    if (req.method !== 'GET' || req.url === '/side-effect') unexpectedRequests++
    if (req.url === '/redirect') {
      res.writeHead(302, { location: 'https://example.com' })
      return res.end()
    }
    res.setHeader('Content-Type', 'text/html')
    res.end(`<!doctype html><style>
      button { appearance:none; background:white; width:120px; height:48px; border:none; }
      button:focus { background:lightblue }
      button:hover { background:orange }
      button:focus-visible { background:lightgray }
      ${req.url === '/idle' ? '' : 'button:active,button[data-held] { background:green; transform:scale(.94) }'}
      ${req.url === '/static' ? '' : 'button { transition: transform 120ms }'}
      ${req.url === '/travel' ? '' : '@media(prefers-reduced-motion:reduce){button{transition:none}}'}
    </style><input type="password" id="pw"><button type="button" id="toggle">Show</button>
    <script>
      const button = document.querySelector('button')
      button.onpointerdown = () => button.setAttribute('data-held','')
      button.onpointerup = button.onpointercancel = () => button.removeAttribute('data-held')
      document.querySelector('button').onclick = event => {
        fetch('/side-effect', {method:'POST'}).catch(()=>{})
        const field = document.querySelector('input')
        const show = field.type === 'password'
        field.type = show ? 'text' : 'password'
        event.currentTarget.setAttribute('aria-pressed', show)
        if (location.pathname !== '/idle') event.currentTarget.textContent = show ? 'Hide' : 'Show'
      }
    </script>`)
  })
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve))
  try {
    const url = 'http://127.0.0.1:' + server.address().port
    const good = await run(url + '/good', '--motion', '--toggle')
    assert.equal(good.code, 0, JSON.stringify(good))
    assert.equal(good.runs.length, 4)
    for (const input of ['keyboard', 'touch']) {
      for (const mode of ['no-preference', 'reduce']) {
        const row = good.runs.find(row => row.input === input && row.mode === mode)
        assert.ok(row.ok && row.feedback && row.release)
        assert.equal(row.motion, mode === 'no-preference')
      }
    }
    for (const [fixture, flags, reason] of [
      ['idle', [], 'No visible control feedback'],
      ['idle', ['--toggle'], 'looks identical'],
      ['static', ['--motion'], 'Missing control motion'],
      ['travel', ['--motion'], 'Spatial motion']
    ]) {
      const failure = await run(url + '/' + fixture, ...flags)
      assert.equal(failure.code, 1, JSON.stringify(failure))
      assert.equal(failure.ok, false)
      assert.ok(failure.runs.some(row => row.error?.includes(reason)), JSON.stringify(failure))
    }
    assert.equal((await run('https://example.com/')).code, 2)
    assert.equal((await run(url + '/redirect')).code, 2)
    assert.equal(unexpectedRequests, 0)
    console.log('Feedback probe verified touch, keyboard, reduced motion, visual changes and network isolation.')
  } finally {
    server.close()
  }
}

test().catch(error => { console.error(error); process.exitCode = 1 })
