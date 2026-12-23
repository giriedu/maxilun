const assert = require('node:assert/strict')

// Run on a fresh Playwright fixture. Only the button is captured, in memory.
module.exports = async function checkPasswordToggle(field, button) {
  assert.equal(await field.getAttribute('type'), 'password')
  assert.ok(await field.evaluate(node => node.value === ''), 'Use an empty password fixture')
  assert.ok(await button.evaluate(node => node.matches('button[type="button"]')),
    'Expected a non-submit password toggle')
  await button.focus()
  const snapshot = async () => {
    assert.ok(await button.evaluate(node => node === document.activeElement), 'Toggle lost focus')
    return button.screenshot({ animations: 'disabled' })
  }
  const hidden = await snapshot()
  await button.press('Space')
  assert.equal(await field.getAttribute('type'), 'text', 'Password was not revealed')
  const shown = await snapshot()
  await button.press('Space')
  assert.equal(await field.getAttribute('type'), 'password', 'Password was not concealed')
  const restored = await snapshot()
  assert.ok(!shown.equals(hidden), 'Password toggle looks identical in both states')
  assert.ok(restored.equals(hidden), 'Password toggle did not return to its initial appearance')
}
