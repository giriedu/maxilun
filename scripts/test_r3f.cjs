// Optional browser regression. Run with the starter dependencies, playwright-core and esbuild.
const assert = require('node:assert/strict');
const path = require('node:path');
const { chromium } = require('playwright-core');
const { buildSync } = require('esbuild');

function triangle() {
  const positions = new Float32Array([-1,-1,0, 1,-1,0, 0,1,0]);
  const data = {
    asset: {version:'2.0'}, scene:0, scenes:[{nodes:[0]}], nodes:[{mesh:0}],
    meshes:[{primitives:[{attributes:{POSITION:0}}]}],
    buffers:[{byteLength:positions.byteLength}],
    bufferViews:[{buffer:0,byteLength:positions.byteLength}],
    accessors:[{bufferView:0,componentType:5126,count:3,type:'VEC3',min:[-1,-1,0],max:[1,1,0]}]
  };
  const json = JSON.stringify(data);
  const chunk = Buffer.from(json.padEnd(Math.ceil(json.length / 4) * 4));
  const header = (...words) => Buffer.from(new Uint32Array(words).buffer);
  return Buffer.concat([header(0x46546c67,2,28+chunk.length+positions.byteLength,
    chunk.length,0x4e4f534a),chunk,header(positions.byteLength,0x004e4942),Buffer.from(positions.buffer)]);
}

async function main() {
  const bundle = buildSync({
    stdin: {resolveDir:path.resolve(__dirname,'..'), loader:'jsx', contents:`
      import React from 'react';
      import {createRoot} from 'react-dom/client';
      import {StarterR3FExperience} from './skills/maxilun-motion/assets/starter-r3f-scene.jsx';
      createRoot(document.body).render(<StarterR3FExperience poster="/poster.svg" />);`},
    nodePaths: (process.env.NODE_PATH || '').split(path.delimiter).filter(Boolean),
    outfile:"app.js", bundle:true, write:false, define:{'process.env.NODE_ENV':'"production"'}
  }).outputFiles;
  const js = bundle.find(file=>file.path.endsWith('.js')).text;
  const css = bundle.find(file=>file.path.endsWith('.css')).text;
  const browser = await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']});
  try {
    // Simulate sustained frame pressure on a high-density screen.
    const slow = await browser.newPage({viewport:{width:375,height:640}, deviceScaleFactor:2});
    await slow.addInitScript(()=>{
      const raf = window.requestAnimationFrame.bind(window);
      window.requestAnimationFrame = callback => raf(()=>setTimeout(()=>callback(performance.now()),50));
    });
    for (const width of [375,768,1280]) {
      const page = await browser.newPage({viewport:{width,height:720},reducedMotion:'reduce'});
      page.setDefaultTimeout(10000);
      const errors = [];
      page.on('pageerror',e=>errors.push(e.message));
      let broken = false;
      const serve = route=>{
        const url = new URL(route.request().url());
        if (url.origin !== 'http://test.local') return route.abort();
        if (url.pathname === '/') return route.fulfill({contentType:'text/html',body:'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="/app.css"><body><script src="/app.js"></script>'});
        if (url.pathname === '/app.css') return route.fulfill({contentType:'text/css',body:css});
        if (url.pathname === '/app.js') return route.fulfill({contentType:'text/javascript',body:js});
        if (url.pathname === '/poster.svg') return route.fulfill({contentType:'image/svg+xml',body:'<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32"/>'});
        return broken ? route.fulfill({status:404}) : route.fulfill({contentType:'model/gltf-binary',body:triangle()});
      };
      if (width === 375) {
        await slow.route('**/*',serve);
        await slow.goto('http://test.local/');
        await slow.getByRole('button',{name:'Jeda'}).waitFor();
        const ratio = () => {
          const canvas = document.querySelector('canvas');
          return canvas.width / canvas.clientWidth;
        };
        assert.equal(await slow.evaluate(ratio),2);
        await slow.waitForFunction(()=> {
          const c = document.querySelector('canvas');
          return c.width < c.clientWidth * 2;
        },null,{timeout:15000});
        const after = await slow.evaluate(ratio);
        assert(after >= 1 && after < 2);
        console.log('Throttled drawing buffer ratio',2,'->',after);
        await slow.close();
      }
      await page.route('**/*',serve);
      await page.goto('http://test.local/');
      const button = name => page.getByRole('button',{name,exact:true});
      const frame = async () => {
        await page.waitForTimeout(220);
        const box = await page.locator('canvas').boundingBox();
        // Exclude the neighboring button's keyboard focus outline.
        return page.screenshot({clip:{...box, height:box.height-6}});
      };
      await button('Putar kiri').waitFor();
      assert.equal(await button('Jeda').count(),0);
      assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
      const initial = await frame();
      const equal = (a,b) => Buffer.compare(a,b) === 0;
      assert(equal(initial,await frame()),'reduced motion drift');
      await page.keyboard.press('Tab');
      assert(await button('Putar kiri').evaluate(el=>el.matches(':focus-visible') && getComputedStyle(el).outlineStyle==='solid'));
      await page.keyboard.press('Enter');
      assert(!equal(initial,await frame()),'keyboard rotation');
      await button('Atur ulang').press('Space');
      assert(equal(initial,await frame()),'reset');
      await page.emulateMedia({reducedMotion:'no-preference'});
      await button('Lanjutkan').click();
      assert(!equal(await frame(),await frame()),'animation');
      await button('Jeda').click();
      assert(equal(await frame(),await frame()),'pause');
      assert.deepEqual(errors,[]);
      broken = true;
      await page.reload();
      await page.getByRole('img').waitFor();
      assert.equal(await page.locator('canvas').count(),0);
      await page.close();
      console.log(width,'reduced motion, rotate, reset, resume, pause, failed GLB passed');
    }
  } finally { await browser.close(); }
}
main().catch(error=>{ console.error(error); process.exitCode=1; });
