// Run with playwright-core and Chrome.
const { chromium } = require('playwright-core');
const { readFileSync } = require('node:fs');
const assert = require('node:assert/strict');

async function main() {
  const browser = await chromium.launch({channel:'chrome'});
  try {
    const page = await browser.newPage({reducedMotion:'reduce'});
    await page.setContent('<form><label>Judul<input name="title"></label><button type="submit">Simpan</button><p role="status"></p></form>');
    const source = readFileSync(require.resolve('../skills/maxilun-motion/assets/draft-save.js'),'utf8');
    await page.addScriptTag({type:'module',content:source + `
      window.calls = [];
      window.dispose = bindDraftSave(document.querySelector('form'), data =>
        new Promise((resolve,reject)=>{
          window.calls.push(data.get('title'));
          window.finish = resolve;
          window.fail = reject;
        }));
    `});
    await page.waitForFunction(()=>window.dispose);
    const title = page.getByLabel('Judul');
    const save = page.getByRole('button');
    const status = page.getByRole('status');
    await title.fill('Buku');
    await page.keyboard.press('Tab');
    await page.keyboard.press('Enter');
    await page.keyboard.press('Enter');
    assert.equal(await status.textContent(),'Menyimpan…');
    assert.deepEqual(await page.evaluate(()=>window.calls),['Buku']);
    await page.evaluate(()=>window.fail());
    assert.equal(await title.inputValue(),'Buku');
    assert.equal(await save.textContent(),'Coba lagi');
    assert(await save.evaluate(el=>document.activeElement===el));
    await page.keyboard.press('Space');
    await title.fill('Buku baru');
    await page.evaluate(()=>window.finish());
    assert.match(await status.textContent(),/terbaru belum disimpan/);
    await save.click();
    await page.evaluate(()=>window.finish());
    assert.equal(await status.textContent(),'Tersimpan.');
    assert.deepEqual(await page.evaluate(()=>window.calls),['Buku','Buku','Buku baru']);
    await save.click();
    await page.evaluate(()=>{window.dispose(); window.finish();});
    assert.equal(await status.textContent(),'');
    console.log('Save: keyboard, duplicate submit, failure, retry, edits during save, success and cleanup passed');
  } finally { await browser.close(); }
}
main().catch(error=>{ console.error(error); process.exitCode=1; });
