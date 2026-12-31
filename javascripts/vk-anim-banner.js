/*!
 * ValkariaRO animated banner (vk-anim-banner)
 *
 * Turns a still banner into a softly animated one without changing the picture:
 *
 *   <div class="vk-anim-banner" data-scene="path/to/scene.json">
 *     <img class="vk-anim-banner__img off-glb" src="banner.webp" width="2000" height="667" alt="...">
 *   </div>
 *
 * The <img> is the static fallback (no JavaScript, reduced motion, old browsers). Every
 * effect is an overlay added on top of it; scene.json says where each effect goes.
 * Optional per-banner overrides on the div: data-speed, data-intensity, data-particles,
 * data-animate="false".
 *
 * Layers: WebGL "breeze" (soft masked resampling of the original image for hair, cloth,
 * breathing, title float and the Poring), CSS light rays and mirror glow, a masked gold
 * sweep over the title, GSAP sparkles, a canvas of motes and petals.
 */
(function () {
  "use strict";

  /* ======================================================================
   *  CONFIGURATION: adjust the feel of every animated banner here.
   * ====================================================================== */
  var CONFIG = {
    speed: 1,              // 1 = as designed, 0.5 = half as fast, 1.5 = faster
    intensity: 1,          // 1 = as designed. Scales movement, glow and sparkle strength (0 to 2)
    particles: 1,          // multiplier for floating motes and petals (0 = none)
    fps: 30,               // redraw rate of the canvas layers (warp + particles)
    maxPixelRatio: 2,      // cap for high-DPI screens (warp layer)
    particlePixelRatio: 1.5,
    mobileWidth: 600,      // below this banner width (CSS px)...
    mobileParticles: 0.5,  // ...use this share of the particles

    layers: {
      warp: true,          // hair, cloth, breathing, title float, Poring bounce (WebGL2)
      title: true,         // gold sweep, glow pulse, glints, sparkles
      light: true,         // window rays, mirror glow and sheen
      twinkles: true,      // highlights on the costume displays
      particles: true,     // motes and petals
      poring: true         // blinking
    },

    timing: {              // seconds; [min, max] picks a random value each time
      titleSweep: 2.6,     // the gold light crossing the lettering
      titleSweepRest: [4.5, 6.5],
      glintEvery: [0.7, 2.0],
      sparkleEvery: [0.9, 2.4],
      twinkleEvery: [1.8, 4.5],
      blinkEvery: [3, 7],
      mirrorSheenEvery: [9, 13],
      petalFall: [7, 12]
    }
  };
  /* ====================================================================== */

  var ENGINE_SRC = (document.currentScript && document.currentScript.src) || location.href;
  var GSAP_SRC = new URL("vendor/gsap.min.js", ENGINE_SRC).href;
  var REDUCE = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : null;
  var instances = [];
  var sceneCache = {};
  var gsapPromise = null;

  /* ---------------------------------------------------------------- utils */
  function rand(a, b) { return a + Math.random() * (b - a); }
  function pick(range) { return Array.isArray(range) ? rand(range[0], range[1]) : range; }
  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function smooth(a, b, x) { var t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); }
  function el(tag, cls, parent) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (parent) parent.appendChild(e);
    return e;
  }
  function num(v, fallback) { var n = parseFloat(v); return isFinite(n) ? n : fallback; }

  function loadGsap() {
    if (window.gsap) return Promise.resolve(window.gsap);
    if (!gsapPromise) {
      gsapPromise = new Promise(function (resolve, reject) {
        var s = document.createElement("script");
        s.src = GSAP_SRC;
        s.async = true;
        s.onload = function () { window.gsap ? resolve(window.gsap) : reject(new Error("GSAP missing")); };
        s.onerror = function () { gsapPromise = null; reject(new Error("GSAP failed to load")); };
        document.head.appendChild(s);
      });
    }
    return gsapPromise;
  }

  function loadScene(url) {
    if (!sceneCache[url]) {
      sceneCache[url] = fetch(url, { credentials: "same-origin" }).then(function (r) {
        if (!r.ok) throw new Error("scene " + r.status);
        return r.json();
      });
      sceneCache[url].catch(function () { delete sceneCache[url]; });
    }
    return sceneCache[url];
  }

  function imageReady(img) {
    if (img.complete && img.naturalWidth) return Promise.resolve();
    return new Promise(function (resolve, reject) {
      img.addEventListener("load", resolve, { once: true });
      img.addEventListener("error", reject, { once: true });
    });
  }

  /* Same displacement maths as the shader, for overlays that must follow a region. */
  function displace(rg, x, y, t) {
    var qx = (x - rg.c[0]) / rg.r[0], qy = (y - rg.c[1]) / rg.r[1];
    var r = Math.sqrt(qx * qx + qy * qy);
    if (r >= 1) return [0, 0];
    var w = 1 - smooth(1 - rg.f, 1, r);
    var s = Math.sin(t * rg.omega + rg.phi);
    if (rg.type === 1) return [0, rg.amp * w * s];
    if (rg.type === 3) {
      var k = 0.5 + 0.5 * s, lift = clamp((1 - qy) * 0.5, 0, 1);
      return [rg.amp * 0.4 * w * qx * k, rg.amp * w * lift * k];
    }
    return [0, 0];
  }

  /* ========================================================== WebGL layer */
  var TYPES = { sway: 0, float: 1, breathe: 2, bounce: 3 };
  var MAX_REGIONS = 32;

  var VERT = "#version 300 es\n" +
    "in vec2 aPos; out vec2 vUv;\n" +
    "void main(){ vUv = vec2(aPos.x * 0.5 + 0.5, 0.5 - aPos.y * 0.5); gl_Position = vec4(aPos, 0.0, 1.0); }";

  var FRAG = "#version 300 es\n" +
    "precision highp float;\n" +
    "uniform sampler2D uTex; uniform vec2 uSize; uniform float uTime; uniform int uCount;\n" +
    "uniform vec4 uA[" + MAX_REGIONS + "]; uniform vec4 uB[" + MAX_REGIONS + "]; uniform float uF[" + MAX_REGIONS + "];\n" +
    "in vec2 vUv; out vec4 outColor;\n" +
    "void main(){\n" +
    "  vec2 p = vUv * uSize; vec2 d = vec2(0.0); float cover = 0.0;\n" +
    "  for (int i = 0; i < " + MAX_REGIONS + "; i++) {\n" +
    "    if (i >= uCount) break;\n" +
    "    vec4 a = uA[i]; vec4 b = uB[i];\n" +
    "    vec2 q = (p - a.xy) / a.zw; float r = length(q);\n" +
    "    if (r >= 1.0) continue;\n" +
    "    float w = 1.0 - smoothstep(1.0 - uF[i], 1.0, r);\n" +
    "    cover = max(cover, smoothstep(0.0, 0.25, 1.0 - r));\n" +
    "    float s = sin(uTime * b.z + b.w);\n" +
    "    if (b.x < 0.5) {\n" +                       // sway: anchored at the top, ripple travels down
    "      float hang = clamp((q.y + 1.0) * 0.5, 0.0, 1.0); hang *= hang;\n" +
    "      d.x += b.y * w * hang * sin(uTime * b.z + b.w - p.y * 0.03);\n" +
    "      d.y += 0.25 * b.y * w * hang * cos(uTime * b.z * 0.8 + b.w - p.x * 0.02);\n" +
    "    } else if (b.x < 1.5) {\n" +                // float
    "      d.y += b.y * w * s;\n" +
    "    } else if (b.x < 2.5) {\n" +                // breathe: rises from the bottom of the region
    "      float lift = clamp((1.0 - q.y) * 0.5, 0.0, 1.0);\n" +
    "      d.y -= b.y * w * lift * (0.5 + 0.5 * s);\n" +
    "    } else {\n" +                               // bounce: squash towards the bottom
    "      float k = 0.5 + 0.5 * s; float lift = clamp((1.0 - q.y) * 0.5, 0.0, 1.0);\n" +
    "      d.y += b.y * w * lift * k; d.x += b.y * 0.4 * w * q.x * k;\n" +
    "    }\n" +
    "  }\n" +
    "  if (cover < 0.002) discard;\n" +
    "  vec4 c = texture(uTex, (p - d) / uSize);\n" +
    "  outColor = vec4(c.rgb * cover, cover);\n" +
    "}";

  function WarpLayer(canvas, img, regions, size) {
    var gl = canvas.getContext("webgl2", { alpha: true, premultipliedAlpha: true, antialias: false, depth: false, stencil: false, powerPreference: "low-power" });
    if (!gl) throw new Error("no webgl2");
    function sh(type, src) {
      var s = gl.createShader(type);
      gl.shaderSource(s, src); gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
      return s;
    }
    var prog = gl.createProgram();
    gl.attachShader(prog, sh(gl.VERTEX_SHADER, VERT));
    gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, FRAG));
    gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(prog));
    gl.useProgram(prog);

    var buf = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, buf);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    var loc = gl.getAttribLocation(prog, "aPos");
    gl.enableVertexAttribArray(loc);
    gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);

    var tex = gl.createTexture();
    gl.bindTexture(gl.TEXTURE_2D, tex);
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);

    var n = Math.min(regions.length, MAX_REGIONS);
    var A = new Float32Array(MAX_REGIONS * 4), B = new Float32Array(MAX_REGIONS * 4), F = new Float32Array(MAX_REGIONS);
    regions.slice(0, n).forEach(function (rg, i) {
      A.set([rg.c[0], rg.c[1], rg.r[0], rg.r[1]], i * 4);
      B.set([rg.type, rg.amp, rg.omega, rg.phi], i * 4);
      F[i] = rg.f;
    });
    gl.uniform1i(gl.getUniformLocation(prog, "uTex"), 0);
    gl.uniform2f(gl.getUniformLocation(prog, "uSize"), size[0], size[1]);
    gl.uniform1i(gl.getUniformLocation(prog, "uCount"), n);
    gl.uniform4fv(gl.getUniformLocation(prog, "uA"), A);
    gl.uniform4fv(gl.getUniformLocation(prog, "uB"), B);
    gl.uniform1fv(gl.getUniformLocation(prog, "uF"), F);
    var uTime = gl.getUniformLocation(prog, "uTime");
    gl.clearColor(0, 0, 0, 0);

    this.lost = false;
    var self = this;
    canvas.addEventListener("webglcontextlost", function (e) { e.preventDefault(); self.lost = true; canvas.style.display = "none"; });

    // The texture is the picture scaled by the browser itself to exactly the canvas size,
    // so wherever nothing moves the layer matches the <img> underneath pixel for pixel.
    var scaled = document.createElement("canvas");
    this.resize = function (w, h) {
      if (canvas.width === w && canvas.height === h && scaled.width === w) return;
      canvas.width = w; canvas.height = h;
      scaled.width = w; scaled.height = h;
      var c2 = scaled.getContext("2d");
      c2.imageSmoothingEnabled = true;
      c2.imageSmoothingQuality = "high";
      c2.drawImage(img, 0, 0, w, h);
      gl.bindTexture(gl.TEXTURE_2D, tex);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, scaled);
      gl.viewport(0, 0, w, h);
    };
    this.draw = function (t) {
      if (self.lost) return;
      gl.clear(gl.COLOR_BUFFER_BIT);
      gl.uniform1f(uTime, t);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    };
    this.destroy = function () {
      var ext = gl.getExtension("WEBGL_lose_context");
      gl.deleteTexture(tex); gl.deleteBuffer(buf); gl.deleteProgram(prog);
      if (ext) ext.loseContext();
    };
  }

  /* ======================================================= particle layer */
  function sprite(size, paint) {
    var c = document.createElement("canvas");
    c.width = size[0]; c.height = size[1];
    paint(c.getContext("2d"), size[0], size[1]);
    return c;
  }

  function ParticleLayer(canvas, scene, count, cfg) {
    var ctx = canvas.getContext("2d");
    var W = scene.size[0], H = scene.size[1];
    var p = scene.particles || {};
    var moteSprite = sprite([32, 32], function (g, w) {
      var grad = g.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2);
      grad.addColorStop(0, "rgba(255,255,255,1)");
      grad.addColorStop(0.25, p.mote || "#ffe9b8");
      grad.addColorStop(1, "rgba(255,220,160,0)");
      g.fillStyle = grad; g.fillRect(0, 0, w, w);
    });
    var petalSprite = sprite([40, 24], function (g, w, h) {
      var grad = g.createLinearGradient(0, 0, w, h);
      grad.addColorStop(0, "#fde3f1");
      grad.addColorStop(0.55, p.petal || "#f6a6d0");
      grad.addColorStop(1, "#d97bb4");
      g.fillStyle = grad;
      g.beginPath();
      g.moveTo(2, h / 2);
      g.bezierCurveTo(w * 0.25, -h * 0.15, w * 0.8, h * 0.05, w - 2, h * 0.38);
      g.lineTo(w * 0.86, h / 2);
      g.lineTo(w - 2, h * 0.62);
      g.bezierCurveTo(w * 0.8, h * 0.95, w * 0.25, h * 1.15, 2, h / 2);
      g.fill();
    });

    function petalX() {
      var r = Math.random();
      return r < 0.55 ? rand(0, W * 0.32) : r < 0.8 ? rand(W * 0.85, W) : rand(0, W);
    }
    var motes = [], petals = [], i;
    for (i = 0; i < Math.round((p.motes || 30) * count); i++) {
      motes.push({ x: rand(0, W), y: rand(0, H), r: rand(1.4, 3.6), vy: -rand(6, 16), sw: rand(4, 12),
        sf: rand(0.15, 0.4), ph: rand(0, 6.28), tw: rand(0.6, 1.6), a: rand(0.25, 0.75) });
    }
    function newPetal(p0, anywhere) {
      p0.x = petalX(); p0.y = anywhere ? rand(-20, H) : rand(-40, -15);
      p0.s = rand(12, 20); p0.vy = H / pick(cfg.timing.petalFall); p0.vx = rand(-18, 26);
      p0.rot = rand(0, 6.28); p0.vr = rand(-0.6, 0.6); p0.fl = rand(0, 6.28); p0.vf = rand(1.2, 2.4);
      p0.sw = rand(10, 24); p0.sf = rand(0.3, 0.6); p0.a = rand(0.55, 0.85);
      return p0;
    }
    for (i = 0; i < Math.round((p.petals || 6) * count); i++) petals.push(newPetal({}, true));

    this.resize = function (w, h) { if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; } };
    this.draw = function (t, dt, intensity) {
      var k = canvas.width / W;
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.setTransform(k, 0, 0, k, 0, 0);
      ctx.globalCompositeOperation = "lighter";
      for (var i = 0; i < motes.length; i++) {
        var m = motes[i];
        m.y += m.vy * dt;
        if (m.y < -10) { m.y = H + 10; m.x = rand(0, W); }
        var x = m.x + Math.sin(t * m.sf + m.ph) * m.sw;
        var a = m.a * (0.55 + 0.45 * Math.sin(t * m.tw + m.ph)) * Math.min(1, intensity);
        if (a <= 0.01) continue;
        ctx.globalAlpha = a;
        var d = m.r * 6;
        ctx.drawImage(moteSprite, x - d / 2, m.y - d / 2, d, d);
      }
      ctx.globalCompositeOperation = "source-over";
      for (i = 0; i < petals.length; i++) {
        var p0 = petals[i];
        p0.y += p0.vy * dt; p0.x += p0.vx * dt; p0.rot += p0.vr * dt;
        if (p0.y > H + 30 || p0.x < -40 || p0.x > W + 40) newPetal(p0, false);
        ctx.globalAlpha = p0.a * Math.min(1, intensity);
        ctx.save();
        ctx.translate(p0.x + Math.sin(t * p0.sf + p0.fl) * p0.sw, p0.y);
        ctx.rotate(p0.rot + Math.sin(t * 0.7 + p0.fl) * 0.4);
        ctx.scale(1, 0.25 + 0.75 * Math.abs(Math.cos(t * p0.vf + p0.fl)));   // slow tumble
        ctx.drawImage(petalSprite, -p0.s / 2, -p0.s * 0.3, p0.s, p0.s * 0.6);
        ctx.restore();
      }
      ctx.globalAlpha = 1;
    };
  }

  /* ============================================================ instance */
  var STAR_SVG = '<svg viewBox="-10 -10 20 20" aria-hidden="true"><path d="M0-10C.7-2.4 2.4-.7 10 0 2.4.7.7 2.4 0 10-.7 2.4-2.4.7-10 0-2.4-.7-.7-2.4 0-10Z" fill="#fff8e1"/><circle r="1.6" fill="#fff"/></svg>';

  function Banner(root, scene, gsap, cfg) {
    var self = this;
    var img = root.querySelector("img");
    var W = scene.size[0], H = scene.size[1];
    var X = function (x) { return (x / W * 100) + "%"; };
    var Y = function (y) { return (y / H * 100) + "%"; };
    var S = function (s) { return (s / W * 100) + "cqw"; };
    var I = cfg.intensity;
    var timing = cfg.timing;

    this.root = root;
    this.alive = true;
    this.running = false;
    this.clock = 0;
    this.events = [];

    root.style.setProperty("--vk-ab-i", String(I));
    root.style.setProperty("--vk-ab-speed", String(cfg.speed));
    var fx = el("div", "vk-ab__fx", root);
    fx.setAttribute("aria-hidden", "true");

    /* regions (shared by shader and overlays) */
    var regions = (scene.warp || []).map(function (r) {
      return { name: r.n, type: TYPES[r.t] || 0, c: r.c, r: r.r, f: r.f == null ? 0.5 : r.f,
        amp: r.a * I, omega: 2 * Math.PI / r.p, phi: (r.ph || 0) * 2 * Math.PI };
    });
    function region(name) { for (var i = 0; i < regions.length; i++) if (regions[i].name === name) return regions[i]; return null; }

    /* L1 warp */
    this.warp = null;
    if (cfg.layers.warp && regions.length) {
      var wc = el("canvas", "vk-ab__warp", fx);
      try { this.warp = new WarpLayer(wc, img, regions, scene.size); }
      catch (e) { wc.remove(); this.warp = null; }
    }

    /* L2 light */
    if (cfg.layers.light) {
      (scene.rays || []).forEach(function (r, i) {
        var ray = el("div", "vk-ab__ray", fx);
        ray.style.left = X(r.x - r.w / 2); ray.style.top = Y(r.y);
        ray.style.width = S(r.w); ray.style.height = S(r.l);
        ray.style.transform = "rotate(" + r.rot + "deg)";
        ray.style.animationDuration = (r.p / cfg.speed) + "s";
        ray.style.animationDelay = (-i * 2.3) + "s";
      });
      if (scene.mirror) {
        var m = scene.mirror, g = m.glow;
        var glow = el("div", "vk-ab__mirror-glow", fx);
        glow.style.left = X(g[0] - g[2]); glow.style.top = Y(g[1] - g[3]);
        glow.style.width = S(g[2] * 2); glow.style.height = S(g[3] * 2);
        var glass = el("div", "vk-ab__mirror", fx);
        glass.style.left = X(m.box[0]); glass.style.top = Y(m.box[1]);
        glass.style.width = S(m.box[2] - m.box[0]); glass.style.height = S(m.box[3] - m.box[1]);
        var sheen = el("i", "", glass);
        this.every(timing.mirrorSheenEvery, function () {
          gsap.fromTo(sheen, { xPercent: -160, opacity: 0 }, { xPercent: 320, duration: 3.2 / cfg.speed, ease: "sine.inOut",
            keyframes: { opacity: [0, 0.9 * Math.min(1, I), 0] } });
        }, 2.5);
      }
    }

    /* star pool for glints, sparkles and twinkles */
    var pool = [];
    function star(parent, x, y, size, dur, drift) {
      var s = null;
      for (var i = 0; i < pool.length; i++) if (!pool[i]._busy && pool[i].parentNode === parent) { s = pool[i]; break; }
      if (!s) { s = el("span", "vk-ab__star", parent); s.innerHTML = STAR_SVG; pool.push(s); }
      s._busy = true;
      s.style.left = X(x); s.style.top = Y(y); s.style.width = s.style.height = S(size);
      gsap.killTweensOf(s);
      gsap.fromTo(s, { xPercent: -50, yPercent: -50, scale: 0, rotation: -30, opacity: 0, y: 0 },
        { duration: dur / cfg.speed, ease: "sine.inOut", rotation: 30, y: drift ? -drift / W * root.clientWidth : 0,
          keyframes: { scale: [0, 1, 0], opacity: [0, Math.min(1, 0.95 * I), 0] },
          onComplete: function () { s._busy = false; } });
    }

    /* L3 title */
    this.titleWrap = null;
    this.titleRegion = null;
    if (cfg.layers.title && scene.title) {
      var T = scene.title, b = T.box;
      var tw = el("div", "vk-ab__titlewrap", fx);
      var tm = el("div", "vk-ab__title", tw);
      tm.style.left = X(b[0]); tm.style.top = Y(b[1]);
      tm.style.width = S(b[2] - b[0]); tm.style.height = S(b[3] - b[1]);
      var maskUrl = "url(\"" + new URL(T.mask, scene._url).href + "\")";
      tm.style.webkitMaskImage = tm.style.maskImage = maskUrl;
      var tglow = el("div", "vk-ab__title-glow", tm);
      tglow.style.animationDuration = (6.8 / cfg.speed) + "s";
      var band = el("i", "vk-ab__title-band", tm);
      this.titleWrap = tw;
      this.titleRegion = this.warp ? region(T.float) : null;   // float only when the picture floats too

      var sweep = function () {
        gsap.fromTo(band, { xPercent: -130 }, { xPercent: 330, duration: timing.titleSweep / cfg.speed, ease: "power1.inOut",
          keyframes: { opacity: [0, Math.min(1, 0.85 * I), Math.min(1, 0.85 * I), 0] } });
        self.at(timing.titleSweep + pick(timing.titleSweepRest), sweep);
      };
      this.at(1.2, sweep);
      if (T.glints && T.glints.length) this.every(timing.glintEvery, function () {
        var p = T.glints[(Math.random() * T.glints.length) | 0];
        star(tw, p[0] + rand(-4, 4), p[1] + rand(-3, 3), rand(16, 26), rand(0.8, 1.2), 0);
      }, 0.6);
      if (T.sparkles && T.sparkles.length) this.every(timing.sparkleEvery, function () {
        var p = T.sparkles[(Math.random() * T.sparkles.length) | 0];
        star(tw, p[0] + rand(-12, 12), p[1] + rand(-10, 10), rand(12, 20), rand(1.1, 1.7), rand(6, 14));
      }, 1.0);
    }

    /* costume display twinkles */
    if (cfg.layers.twinkles && scene.twinkles && scene.twinkles.length) {
      var tl = el("div", "vk-ab__layer", fx);
      this.every(timing.twinkleEvery, function () {
        var p = scene.twinkles[(Math.random() * scene.twinkles.length) | 0];
        star(tl, p[0] + rand(-5, 5), p[1] + rand(-5, 5), rand(10, 16), rand(0.9, 1.4), 0);
      }, 1.5);
    }

    /* L5 Poring blink */
    this.poring = null;
    if (cfg.layers.poring && scene.poring) {
      var P = scene.poring, lids = [], wraps = [];
      var pw = el("div", "vk-ab__layer", fx);
      P.eyes.forEach(function (e) {
        var wrap = el("span", "vk-ab__lidwrap", pw);       // follows the bounce (set per frame)
        wrap.style.left = X(e[0] - P.eye[0] / 2); wrap.style.top = Y(e[1] - P.eye[1] / 2);
        wrap.style.width = S(P.eye[0]); wrap.style.height = S(P.eye[1]);
        var lid = el("span", "vk-ab__lid", wrap);           // closes (GSAP scaleY)
        lid.style.setProperty("--lid", P.lid);
        lid.style.setProperty("--line", P.line);
        wrap._eye = e;
        wraps.push(wrap);
        lids.push(lid);
      });
      this.poring = { wraps: wraps, region: this.warp ? region(P.region) : null };
      var blink = function () {
        var tlb = gsap.timeline();
        tlb.to(lids, { scaleY: 1, duration: 0.07, ease: "power2.in" })
           .to(lids, { scaleY: 0, duration: 0.11, ease: "power2.out" }, "+=0.06");
        if (Math.random() < 0.25) tlb.to(lids, { scaleY: 1, duration: 0.07, ease: "power2.in" }, "+=0.12")
           .to(lids, { scaleY: 0, duration: 0.11, ease: "power2.out" }, "+=0.05");
        self.at(pick(timing.blinkEvery), blink);
      };
      this.at(pick(timing.blinkEvery), blink);
    }

    /* L4 particles */
    this.particles = null;
    this.particleCanvas = null;
    var share = cfg.particles * (root.clientWidth < cfg.mobileWidth ? cfg.mobileParticles : 1);
    if (cfg.layers.particles && share > 0 && scene.particles) {
      this.particleCanvas = el("canvas", "vk-ab__particles", fx);
      this.particles = new ParticleLayer(this.particleCanvas, scene, share, cfg);
    }

    /* sizing */
    this.resize = function () {
      var w = root.clientWidth, h = root.clientHeight;
      if (!w || !h) return;
      var dpr = window.devicePixelRatio || 1;
      if (self.warp) {
        var kw = Math.min(dpr, cfg.maxPixelRatio);
        var ww = Math.min(Math.round(w * kw), W);
        self.warp.resize(ww, Math.round(ww * H / W));
      }
      if (self.particles) {
        var kp = Math.min(dpr, cfg.particlePixelRatio);
        self.particles.resize(Math.round(w * kp), Math.round(h * kp));
      }
      self.cssScale = w / W;
    };
    this.resize();
    this.ro = window.ResizeObserver ? new ResizeObserver(this.resize) : null;
    if (this.ro) this.ro.observe(root);

    /* frame loop (driven by GSAP's ticker, throttled to cfg.fps) */
    var acc = 0, last = 0, step = 1 / cfg.fps;
    this.tick = function (time, deltaMs) {
      var dt = Math.min(deltaMs / 1000, 0.1);
      acc += dt;
      if (acc < step - 0.002) return;
      var frame = Math.min(acc, 0.1) * cfg.speed;
      acc = 0;
      self.clock += frame;
      self.runEvents();
      self.render(frame);
    };
    this.render = function (frameDt) {
      var t = self.clock;
      if (self.warp) self.warp.draw(t);
      if (self.particles) self.particles.draw(t, frameDt, I);
      var k = self.cssScale || 0;
      if (self.titleWrap && self.titleRegion) {
        var rg = self.titleRegion;
        self.titleWrap.style.transform = "translate3d(0," + (rg.amp * Math.sin(t * rg.omega + rg.phi) * k).toFixed(3) + "px,0)";
      }
      if (self.poring && self.poring.region) {
        self.poring.wraps.forEach(function (w) {
          var d = displace(self.poring.region, w._eye[0], w._eye[1], t);
          w.style.transform = "translate3d(" + (d[0] * k).toFixed(3) + "px," + (d[1] * k).toFixed(3) + "px,0)";
        });
      }
    };
    this.render(0);

    /* pause when off-screen or the tab is hidden */
    this.visible = true;
    this.io = window.IntersectionObserver ? new IntersectionObserver(function (entries) {
      self.visible = entries[entries.length - 1].isIntersecting;
      self.update();
    }) : null;
    if (this.io) this.io.observe(root);
    this.onVis = function () { self.update(); };
    document.addEventListener("visibilitychange", this.onVis);

    this.update = function () {
      var run = self.alive && self.visible && !document.hidden;
      if (run === self.running) return;
      self.running = run;
      root.classList.toggle("is-paused", !run);
      if (run) gsap.ticker.add(self.tick); else gsap.ticker.remove(self.tick);
    };
    this.gsap = gsap;
    this.fx = fx;
    root.classList.add("is-animated");
    this.update();
  }

  /* Events run on the banner's own clock, so they pause with it. */
  Banner.prototype.at = function (delay, fn) { this.events.push({ t: this.clock + delay, fn: fn }); };
  Banner.prototype.every = function (range, fn, first) {
    var self = this;
    var loop = function () { fn(); self.at(pick(range), loop); };
    this.at(first == null ? pick(range) : first, loop);
  };
  Banner.prototype.runEvents = function () {
    if (!this.events.length) return;
    var due = [], keep = [], now = this.clock;
    this.events.forEach(function (e) { (e.t <= now ? due : keep).push(e); });
    this.events = keep;
    due.forEach(function (e) { e.fn(); });
  };
  Banner.prototype.destroy = function () {
    this.alive = false;
    this.update();
    if (this.ro) this.ro.disconnect();
    if (this.io) this.io.disconnect();
    document.removeEventListener("visibilitychange", this.onVis);
    this.gsap.killTweensOf(this.fx.querySelectorAll("*"));
    if (this.warp) this.warp.destroy();
    this.fx.remove();
    this.root.classList.remove("is-animated", "is-paused");
  };

  /* ============================================================ bootstrap */
  function settings(root) {
    var d = root.dataset, c = JSON.parse(JSON.stringify(CONFIG));
    c.speed = clamp(num(d.speed, c.speed), 0.1, 4);
    c.intensity = clamp(num(d.intensity, c.intensity), 0, 2);
    c.particles = clamp(num(d.particles, c.particles), 0, 3);
    return c;
  }

  function start(root) {
    if (root._vkBanner || root._vkStarting || root.dataset.animate === "false") return;
    if (REDUCE && REDUCE.matches) return;
    var url = new URL(root.dataset.scene, location.href).href;
    var img = root.querySelector("img");
    if (!img) return;
    root._vkStarting = true;
    Promise.all([loadScene(url), loadGsap(), imageReady(img)]).then(function (res) {
      root._vkStarting = false;
      if (!root.isConnected || root._vkBanner || (REDUCE && REDUCE.matches)) return;
      var scene = res[0];
      scene._url = url;
      root._vkBanner = new Banner(root, scene, res[1], settings(root));
      instances.push(root._vkBanner);
    }).catch(function (e) {
      root._vkStarting = false;
      if (window.console) console.warn("[vk-anim-banner] staying static:", e && e.message);
    });
  }

  function stopAll(onlyDetached) {
    instances = instances.filter(function (b) {
      if (onlyDetached && b.root.isConnected) return true;
      b.destroy();
      b.root._vkBanner = null;
      return false;
    });
  }

  function scan() {
    stopAll(true);
    var roots = document.querySelectorAll(".vk-anim-banner[data-scene]");
    for (var i = 0; i < roots.length; i++) start(roots[i]);
  }

  if (REDUCE) {
    var onReduce = function () { if (REDUCE.matches) stopAll(false); else scan(); };
    if (REDUCE.addEventListener) REDUCE.addEventListener("change", onReduce); else REDUCE.addListener(onReduce);
  }

  // Material for MkDocs instant navigation swaps pages without a reload: rescan on each page.
  if (window.document$ && typeof window.document$.subscribe === "function") window.document$.subscribe(scan);
  else if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", scan);
  else scan();

  window.VkAnimBanner = { config: CONFIG, rescan: scan, stop: function () { stopAll(false); } };
})();
