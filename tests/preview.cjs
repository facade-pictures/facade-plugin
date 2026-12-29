// Optional local integration test. Install Playwright separately and set
// FACADE_TEST_BROWSER to the path of a Chromium-family executable.
const assert = require("node:assert/strict");
const {readFileSync} = require("node:fs");
const {join} = require("node:path");
const {chromium} = require("playwright");
const template = readFileSync(join(__dirname, "../skills/facade-photo-editor/assets/preview.html"), "utf8");

async function exercise(page) {
  const data = await page.evaluate(() => {
    const canvas = document.createElement("canvas");
    canvas.width = 1024;
    canvas.height = 682;
    const ctx = canvas.getContext("2d");
    const pictures = [];
    for (let i=0; i<4; i++) {
      const gradient = ctx.createLinearGradient(0, 0, canvas.width, canvas.height);
      gradient.addColorStop(0, ["#10304f", "#072541", "#3f5577", "#52aabd"][i]);
      gradient.addColorStop(.63, ["#ededef", "#607886", "#c5b88a", "#f0d7b4"][i]);
      gradient.addColorStop(1, ["#30231f", "#100911", "#872e44", "#db9875"][i]);
      ctx.fillStyle = gradient;
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.fillStyle = "#ffba77";
      ctx.beginPath(); ctx.arc(730, 200, 66, 0, Math.PI*2); ctx.fill();
      pictures.push({image:canvas.toDataURL("image/jpeg", .91).split(",")[1], geometry:"same",
        revision:i, values:i ? [[-12], [0], [25]][i-1] : []});
    }
    return {meta:{session:"one",project:"two",frame:"three",baseRevision:0,version:4,area:"full"},
      size:[canvas.width,canvas.height], lang:"ru", axes:[{label:"Плотность неба", values:[-12,0,25], recommended:0}],
      blend:{kind:"tone-color",aligned:true}, pictures};
  });
  const html = template.replaceAll("@NONCE@", "e705a60b877bdabd4adf74b00905f472")
    .replace("@DATA@", () => JSON.stringify(data).replaceAll("<", "\\u003c"));
  assert.ok(Buffer.byteLength(html) < 1_000_000);
  await page.setContent(html);
  await page.waitForSelector("#facade-preview[data-ready=true]", {timeout: 5000});
  const result = await page.evaluate(async () => {
    const data = JSON.parse(document.querySelector("#facade-data").textContent);
    const $ = sel => document.querySelector("#facade-preview " + sel);
    const root = document.querySelector("#facade-preview");
    const check = (v, why) => { if (!v) throw new Error(why); };
    const canvas = $("canvas"), gl = canvas.getContext("webgl2");
    check(root.dataset.backend === "webgl2" && gl, "real WebGL2 context required");
    const info = gl.getExtension("WEBGL_debug_renderer_info");
    const renderer = info ? gl.getParameter(info.UNMASKED_RENDERER_WEBGL) : "undisclosed";
    const output = $("textarea");
    const choose = () => { $(".fp-use").click(); return JSON.parse(output.value); };
    const move = n => {
      $("input").value = n;
      $("input").dispatchEvent(new Event("input"));
    };
    const next = () => new Promise(resolve => requestAnimationFrame(resolve));
    const compare = (id, value) => {
      const img = $("img:not([hidden])");
      check(img && img.src.split(",")[1] === data.pictures[id].image && $("canvas").hidden, "direct original JPEG");
      const choice = choose();
      check(choice.revision === id && choice.original === (id === 0) && !choice.approximate, "exact choice");
      check(id ? choice.values[0].value === value : !choice.values.length, "exact value");
      check(Object.keys(data.meta).every(k => data.meta[k] === choice[k]), "choice metadata");
    };
    compare(2, 0);
    $(".fp-before").click(); compare(0);
    $(".fp-hide").click(); check($(".fp-overlay").hidden, "hide controls");
    $(".fp-reset").click(); compare(2, 0);
    check(!$(".fp-overlay").hidden, "reset controls");
    for (const [i,v] of data.axes[0].values.entries()) {
      move(i*100); await next(); compare(i+1, v);
    }
    const zoom = $("select"), viewport = $(".fp-viewport");
    zoom.value = "2"; zoom.dispatchEvent(new Event("change"));
    check(viewport.scrollWidth >= viewport.clientWidth * 1.99, "zoom");
    const left = viewport.scrollLeft;
    move(40);
    check(!output.value && $(".fp-reply").hidden, "stale choice");
    const estimate = choose(); // Flush a pending frame before a rapid choice.
    check(estimate.approximate && estimate.revision === null && estimate.values[0].value === -7.2, "estimate");
    check(root.dataset.approximate === "true" && $("output").textContent.includes("≈"), "estimate label");
    check(viewport.scrollLeft === left && !canvas.hidden && !$("img:not([hidden])"), "same zoom on canvas");
    $(".fp-before").click(); compare(0); $(".fp-before").click();
    check(viewport.scrollLeft === left && !canvas.hidden, "same zoom after compare");

    const ctx = document.createElement("canvas");
    ctx.width = canvas.width; ctx.height = canvas.height;
    const buffer = ctx.getContext("2d", {willReadFrequently:true});
    const pixels = () => {
      buffer.drawImage($("canvas"), 0, 0);
      return buffer.getImageData(0, 0, canvas.width, canvas.height).data;
    };
    // Measure synchronous input -> draw -> single-pixel readback without vsync.
    // Five warm-ups, then the median across 30 draws. No decode or model calls.
    function benchmark(useGL) {
      const raf = window.requestAnimationFrame, values = [];
      let run;
      const pixel = new Uint8Array(4);
      const fallback = useGL ? null : $("canvas").getContext("2d");
      try {
        window.requestAnimationFrame = fn => { run = fn; return 0; };
        for (let i=0; i<35; i++) {
          const start = performance.now();
          move(1 + i * 11 % 98 + (i % 2)*100);
          run();
          if (useGL) gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, pixel);
          else fallback.getImageData(0, 0, 1, 1);
          if (i>=5) values.push(performance.now()-start);
        }
      } finally { window.requestAnimationFrame = raf; }
      return Number(values.sort((a,b) => a-b)[15].toFixed(3));
    }
    const gpuMs = benchmark(true);
    move(40); await next(); const low = pixels();
    move(168); await next(); const high = pixels();
    check(choose().values[0].value === 17, "second interval");
    const lost = new Promise(resolve => canvas.addEventListener("webglcontextlost", resolve, {once:true}));
    gl.getExtension("WEBGL_lose_context").loseContext();
    await lost;
    check(root.dataset.backend === "cpu" && $("canvas") !== canvas && !output.value, "CPU recovery");
    function maxError(a, b) {
      let max = 0;
      for (let i=0; i<a.length; i++) max = Math.max(max, Math.abs(a[i]-b[i]));
      return max;
    }
    const highError = maxError(high, pixels());
    move(40); await next(); const lowError = maxError(low, pixels());
    check(Math.max(lowError, highError) <= 1, "full-frame CPU and WebGL readback");
    const cpuMs = benchmark(false);
    $(".fp-reset").click(); compare(2, 0);
    const failures = [
      p => {p.axes.push(p.axes[0]);}, p => {p.axes[0].discrete=true;},
      p => {p.pictures[3].geometry="moved";}, p => {p.pictures[3].project="different";},
      p => {p.pictures[1].values=[-12,0];}, p => {p.blend.kind="warp";},
      p => {p.blend.aligned=false;}, p => {p.size[0]--;}, p => {p.pictures[2].image="/9j/invalid";}
    ];
    for (const mutate of failures) {
      const bad = structuredClone(data); mutate(bad);
      let blocked = false;
      try { await FacadePreview.mount(document.createElement("div"), bad); } catch {blocked = true;}
      check(blocked, "incompatible data");
    }
    const getContext = HTMLCanvasElement.prototype.getContext;
    HTMLCanvasElement.prototype.getContext = function(name, ...args) {
      return name === "webgl2" ? null : getContext.call(this, name, ...args);
    };
    let sent;
    try { await FacadePreview.mount(root, data, choice => { sent = choice; }); }
    finally { HTMLCanvasElement.prototype.getContext = getContext; }
    move(40); await next();
    check(!sent && root.dataset.backend === "cpu" && maxError(low, pixels()) <= 1, "no WebGL");
    choose();
    check(sent.approximate && sent.values[0].value === -7.2, "explicit host action");
    $(".fp-reset").click();
    return {renderer, size:data.size, gpuMs, cpuMs, lowError, highError, blocked:failures.length};
  });
  for (const width of [320, 1040]) {
    await page.setViewportSize({width,height:800});
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  }
  console.log(JSON.stringify(result));
}

(async () => {
  const browser = await chromium.launch({executablePath:process.env.FACADE_TEST_BROWSER,
    args:["--disable-background-networking","--disable-component-update","--disable-sync","--disable-extensions",
          "--host-resolver-rules=MAP * ~NOTFOUND"]});
  try {
    const page = await browser.newPage({offline:true});
    const requests = [], errors = [];
    await page.route("**/*", route => { requests.push(route.request().resourceType()); return route.abort(); });
    page.on("pageerror", e => errors.push(e.message));
    await exercise(page);
    assert.deepEqual(errors, []);
    assert.deepEqual(requests, []);
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
