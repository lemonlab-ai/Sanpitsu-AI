const {chromium} = require("playwright");
const {pathToFileURL} = require("node:url");
const path = require("node:path");
const assert = require("node:assert/strict");

(async () => {
  const browser = await chromium.launch({channel:process.env.CI ? undefined : "msedge",headless:true});
  try {
    const page = await browser.newPage({viewport:{width:1360,height:960}});
    const errors = [];
    page.on("pageerror", e => errors.push(e.message));
    page.on("requestfailed", r => errors.push(r.url().slice(0,100)));
    for(const file of ["dist/web/index.html","dist/offline/sanpitsu.html"]){
      await page.goto(pathToFileURL(path.resolve(__dirname,"..",file)).href);
      for(const [book,n] of [["shi",276],["hongyi",268],["wen",294]]){
        await page.click('[data-book="'+book+'"]');
        assert.equal(await page.locator("#grid button").count(),n);
        for(const mode of [0,1,2,3]){
          await page.locator("#modes button").nth(mode).click();
          if(mode===3) assert.equal(await page.locator("#grid svg").count(),n);
          else await page.locator("#grid img").evaluateAll(images=>Promise.all(images.map(i=>i.decode())));
        }
        await page.click("#begin");
        assert.match(await page.innerText("#title"),/^觀.*正文 1$/);
        assert.equal(await page.isVisible("#strokeLabel"),book==="wen");
        await page.click("#exit");
        await page.click("#open");
        assert.match(await page.innerText("#title"),/^五/);
        await page.click("#exit");
        await page.locator("#grid button").nth(book==="wen" ? 2 : 0).click();
        await page.click("#dup");
        await page.click("#exit");
        console.log(file,book,n);
      }
    }
    assert.deepEqual(errors,[]);
  } finally {await browser.close()}
})();
