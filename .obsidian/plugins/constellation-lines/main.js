/* Constellation Lines: draws the graph's links as GPU meshes inside Obsidian's own graph scene, so lines
   and dots always move in the same frame and panning or zooming costs no extra work here.
   The scene it joins (PIXI, positions, hovered note) is not a public API. If an Obsidian update
   changes it, the plugin steps aside and the normal lines come back. */
"use strict";
const { Plugin, PluginSettingTab, Setting, Notice } = require("obsidian");

const DEFAULTS = { curve: 0.22, strength: 1, dotted: true, sparks: 1, layoutApplied: false };

// Graph spacing and folder colors, applied once on first run and from the settings button.
const LAYOUT = {
  textFadeMultiplier: 0.5, nodeSizeMultiplier: 0.8, lineSizeMultiplier: 0.7,
  centerStrength: 0.7, repelStrength: 12, linkStrength: 1, linkDistance: 120, scale: 0.32,
};
const FOLDER_COLORS = {
  "01-Projects": 0xdea97c, "02-Research": 0x8bb9aa, "03-People": 0xdba6b5, "04-Ideas": 0xdec480,
  "05-Preferences": 0xc2adcd, "06-Sessions": 0x97bbcc, "07-Reference": 0xa8c494, "08-Templates": 0xe2988a,
};

const LINE_STEPS = 32;
const SPARK_STEPS = 14;
const LINE_FLOATS = 12; // two ends (4), two colors (6), dotted, lit
const SPARK_FLOATS = 7; // two ends (4), head, tail, fade
const MAX_HOVER_SPARKS = 60;
const IDLE_FRAME_MS = 1000 / 60; // spark speed while the graph is otherwise still

const topFolder = (id) => (id.includes("/") ? id.slice(0, id.indexOf("/")) : "");
const isUsable = (r) =>
  !!r && Array.isArray(r.nodes) && Array.isArray(r.links) && !!r.containerEl && !!r.colors &&
  [r.scale, r.panX, r.panY, r.width, r.height, r.idleFrames].every(Number.isFinite);

// Shared by both shaders: a link's curve in screen pixels, whatever the zoom.
const CURVE_GLSL = `
  precision highp float;
  attribute vec4 aEnds;
  uniform mat3 translationMatrix, projectionMatrix;
  uniform float uCurve;
  vec2 A, B, C;
  void loadCurve() {
    A = (translationMatrix * vec3(aEnds.xy, 1.0)).xy;
    B = (translationMatrix * vec3(aEnds.zw, 1.0)).xy;
    vec2 d = B - A;
    C = (A + B) * 0.5 + vec2(-d.y, d.x) * uCurve;
  }
  vec2 pointAt(float t) { return mix(mix(A, C, t), mix(C, B, t), t); }
  vec2 slopeAt(float t) { return 2.0 * mix(C - A, B - C, t); }
  vec4 place(vec2 p, vec2 slope, float across) {
    vec2 dir = slope / max(length(slope), 1e-4);
    return vec4((projectionMatrix * vec3(p + vec2(-dir.y, dir.x) * across, 1.0)).xy, 0.0, 1.0);
  }
`;

const LINE_VERT = CURVE_GLSL + `
  attribute vec3 aStep; // place on the curve, share of its length so far, side
  attribute vec3 aFrom, aTo;
  attribute vec2 aKind;
  uniform float uWidth, uFocus;
  varying vec4 vColor;
  varying vec3 vShape; // across, along, half width
  varying float vDotted;
  void main() {
    loadCurve();
    float half_ = 0.5 * uWidth * mix(1.0, 1.45, aKind.x) * mix(1.0, 1.35, aKind.y * uFocus);
    float across = aStep.z * (half_ + 1.0);
    vShape = vec3(across, aStep.y * distance(A, B), half_);
    vDotted = aKind.x;
    vColor = vec4(mix(aFrom, aTo, aStep.x), mix(mix(0.72, 0.9, aKind.x), mix(0.12, 1.0, aKind.y), uFocus));
    gl_Position = place(pointAt(aStep.x), slopeAt(aStep.x), across);
  }
`;
const LINE_FRAG = `
  precision highp float;
  varying vec4 vColor;
  varying vec3 vShape;
  varying float vDotted;
  void main() {
    float gap = vShape.z * 5.8;
    float along = mod(vShape.y + gap * 0.5, gap) - gap * 0.5;
    float d = vDotted > 0.5 ? length(vec2(along, vShape.x)) : abs(vShape.x);
    float a = vColor.a * clamp(vShape.z + 0.5 - d, 0.0, 1.0);
    gl_FragColor = vec4(vColor.rgb * a, a);
  }
`;

const SPARK_VERT = CURVE_GLSL + `
  attribute vec2 aStep; // tail to head, side
  attribute vec3 aSpark;
  uniform float uDpr;
  varying vec2 vAt; // pixels from the head
  varying float vTail, vFade;
  void main() {
    loadCurve();
    float head = aSpark.x, tail = aSpark.y;
    float dir = head < tail ? -1.0 : 1.0;
    float speed = max(length(slopeAt(head)), 1.0);
    float glow = 7.0 * uDpr / speed;
    float back = max(abs(head - tail), glow);
    float t = head + dir * mix(-back, glow, aStep.x);
    vAt = vec2((t - head) * dir * speed, aStep.y * 7.0 * uDpr) / uDpr;
    vTail = max(abs(head - tail) * speed / uDpr, 0.01);
    vFade = aSpark.z;
    gl_Position = place(pointAt(t), slopeAt(t), aStep.y * 7.0 * uDpr);
  }
`;
const SPARK_FRAG = `
  precision highp float;
  varying vec2 vAt;
  varying float vTail, vFade;
  float disc(float r) { return clamp(r + 0.5 - length(vAt), 0.0, 1.0); }
  void main() {
    float u = clamp(1.0 + vAt.x / vTail, 0.0, 1.0);
    float tail = vAt.x > 0.0 ? 0.0 : 0.9 * u * u * clamp(1.55 - abs(vAt.y), 0.0, 1.0);
    float clear = (1.0 - tail) * (1.0 - 0.12 * disc(6.0)) * (1.0 - 0.25 * disc(3.6)) * (1.0 - disc(1.9));
    float a = (1.0 - clear) * vFade;
    gl_FragColor = vec4(vec3(1.0, 0.957, 0.847) * a, a);
  }
`;

class LineLayer {
  constructor(plugin, renderer) {
    this.plugin = plugin;
    this.renderer = renderer;
    this.host = renderer.containerEl;
    this.win = this.host.ownerDocument.defaultView;
    this.still = this.win.matchMedia("(prefers-reduced-motion: reduce)");
    this.focus = 0; // 0 to 1: how far the rest has dimmed for the hovered note
    this.sparks = [];
    this.pool = [];
    this.tick = this.tick.bind(this);
    this.frame = this.win.requestAnimationFrame(this.tick);
  }

  destroy() {
    this.win.cancelAnimationFrame(this.frame);
    this.detach();
    this.renderer.testCSS?.(); // rereads the theme, which brings the normal lines back
  }

  detach() {
    for (const mesh of [this.lines, this.glints]) {
      if (!mesh || mesh.destroyed) continue;
      mesh.parent?.removeChild(mesh);
      mesh.geometry.destroy();
      mesh.destroy();
    }
    this.lines = this.glints = this.hanger = null;
  }

  // Obsidian draws while anything moves and then stops. This keeps sparks going once it has.
  tick(now) {
    this.frame = this.win.requestAnimationFrame(this.tick);
    const r = this.renderer;
    if (!isUsable(r)) return this.plugin.stepAside();
    if (!r.px || !r.hanger || !this.host.offsetParent) return; // still loading, or in a hidden tab
    this.guard(() => {
      if (this.hanger !== r.hanger) this.attach();
      this.hideNativeLines();
      if (r.idleFrames <= 60 || !this.sparking() || now - this.drawnAt < IDLE_FRAME_MS - 2) return;
      r.px.render();
    });
  }

  guard(work) {
    try {
      work();
    } catch (e) {
      console.error("Constellation Lines:", e);
      this.win.setTimeout(() => this.plugin.stepAside()); // not in the middle of Obsidian's drawing
    }
  }

  sparking() {
    return this.plugin.settings.sparks > 0 && !this.still.matches;
  }

  attach() {
    this.detach();
    const side = [-1, 1];
    this.lines = this.addMesh(LINE_VERT, LINE_FRAG, { uCurve: 0, uWidth: 1, uFocus: 0 }, 3, LINE_FLOATS,
      [["aEnds", 4], ["aFrom", 3], ["aTo", 3], ["aKind", 2]], -2);
    this.glints = this.addMesh(SPARK_VERT, SPARK_FRAG, { uCurve: 0, uDpr: 1 }, 2, SPARK_FLOATS,
      [["aEnds", 4], ["aSpark", 3]], -1);
    this.glints.base.update(new Float32Array(
      Array.from({ length: SPARK_STEPS + 1 }, (_, i) => side.flatMap((s) => [i / SPARK_STEPS, s])).flat()));
    this.hanger = this.renderer.hanger;
    this.links = this.look = this.places = this.bend = null;
    this.drawnAt = performance.now();

    // Obsidian moves the dots, then draws the scene. Updating here lands in that same frame.
    const draw = this.lines.render;
    this.lines.render = (gl) => {
      this.guard(() => this.update());
      if (this.lines?.geometry.instanceCount) draw.call(this.lines, gl);
    };
    const drawGlints = this.glints.render;
    this.glints.render = (gl) => { if (this.glints?.geometry.instanceCount) drawGlints.call(this.glints, gl); };
    this.renderer.changed();
  }

  // One ribbon shape, repeated by the GPU for every link or spark.
  addMesh(vert, frag, uniforms, stepSize, floats, parts, zIndex) {
    const { Buffer, Geometry, Mesh, Shader, DRAW_MODES, TYPES } = this.win.PIXI ?? window.PIXI;
    const base = new Buffer(new Float32Array(stepSize), true, false);
    const items = new Buffer(new Float32Array(floats), false, false);
    const geometry = new Geometry().addAttribute("aStep", base, stepSize);
    let start = 0;
    for (const [name, size] of parts) {
      geometry.addAttribute(name, items, size, false, TYPES.FLOAT, floats * 4, start * 4, true);
      start += size;
    }
    geometry.instanced = true;
    geometry.instanceCount = 0;
    const mesh = new Mesh(geometry, Shader.from(vert, frag, uniforms), undefined, DRAW_MODES.TRIANGLE_STRIP);
    Object.assign(mesh, { base, items, zIndex, eventMode: "none", calculateBounds() {} });
    this.renderer.hanger.addChild(mesh);
    return mesh;
  }

  // Obsidian reloads these colors on every theme change, so this is checked each frame.
  hideNativeLines() {
    const { line, lineHighlight } = this.renderer.colors;
    if (line.a === 0 && lineHighlight.a === 0) return;
    line.a = lineHighlight.a = 0;
    this.renderer.changed();
  }

  update() {
    const r = this.renderer, { settings } = this.plugin, now = performance.now();
    const dt = Math.min(now - this.drawnAt, 100) / 1000;
    this.drawnAt = now;
    this.bendTo(settings.curve);

    const hover = r.getHighlightNode?.() ?? null;
    if (hover) this.lit = hover;
    const goal = hover ? 1 : 0;
    if (this.focus !== goal) {
      this.focus += (goal - this.focus) * (1 - Math.exp(-dt * 16));
      if (Math.abs(goal - this.focus) < 0.01) this.focus = goal;
      r.idleFrames = 0;
    }
    if (this.focus === 0) this.lit = null;

    this.updateLines();
    const u = this.lines.shader.uniforms;
    u.uCurve = settings.curve;
    u.uWidth = 1.9 * r.fLineSizeMult * settings.strength * this.win.devicePixelRatio;
    u.uFocus = this.focus;
    this.updateSparks(hover, dt, now);
  }

  // Every link has the same shape at a different size, so the spacing of dots along it is worked out once.
  bendTo(curve) {
    if (this.bend === curve) return;
    this.bend = curve;
    const out = [], at = (t) => [t, 2 * t * (1 - t) * curve];
    let length = 0;
    for (let i = 0; i <= LINE_STEPS; i++) {
      const [x, y] = at(i / LINE_STEPS), [px, py] = at(Math.max(0, i - 1) / LINE_STEPS);
      length += Math.hypot(x - px, y - py);
      out.push(i / LINE_STEPS, length, -1, i / LINE_STEPS, length, 1);
    }
    this.lines.base.update(new Float32Array(out));
  }

  // Data only goes to the GPU when notes moved, or when links, colors or the hovered note changed.
  updateLines() {
    const r = this.renderer, c = r.colors;
    let places = 0, looks = 0;
    for (const n of r.nodes) {
      places = (places * 31 + n.x * 7 + n.y * 13) % 1e12;
      looks = (looks * 31 + n.weight * 7 + (n.rendered ? 1 : 0) + this.colorOf(n) * 2) % 1e12;
    }
    const look = [looks, this.lit?.id ?? "", this.plugin.version, c.fill.rgb].join();
    const sameLinks = this.links?.length === r.links.length && this.links.every((l, i) => l === r.links[i]);
    if (!sameLinks || look !== this.look) {
      this.links = r.links.slice();
      this.look = look;
      this.sortLinks();
    } else if (places === this.places) return;
    this.places = places;
    const data = this.data;
    this.drawn.forEach(({ a, b }, i) => {
      const o = i * LINE_FLOATS;
      data[o] = a.x; data[o + 1] = a.y; data[o + 2] = b.x; data[o + 3] = b.y;
    });
    this.lines.items.update(data);
    this.lines.geometry.instanceCount = this.drawn.length;
  }

  sortLinks() {
    const { dotted } = this.plugin.settings, lit = this.lit;
    this.drawn = [];
    for (const { source: s, target: t } of this.links) {
      if (!s.rendered || !t.rendered || s === t) continue;
      if (Object.hasOwn(s.reverse, t.id) && s.id.localeCompare(t.id) < 0) continue; // drawn once per pair
      // From the busier note to the quieter one, so links fan out of hubs the same way.
      const flip = t.weight > s.weight || (t.weight === s.weight && t.id < s.id);
      const dots = dotted && (topFolder(s.id) !== topFolder(t.id) || s.type === "unresolved" || t.type === "unresolved");
      this.drawn.push({ a: flip ? t : s, b: flip ? s : t, dots, lit: s === lit || t === lit });
    }
    this.drawn.sort((x, y) => x.lit - y.lit); // the hovered note's links go on top
    this.data = new Float32Array(Math.max(1, this.drawn.length) * LINE_FLOATS);
    this.drawn.forEach((l, i) => {
      const from = this.colorOf(l.a), to = this.colorOf(l.b);
      this.data.set([from >> 16, (from >> 8) & 255, from & 255, to >> 16, (to >> 8) & 255, to & 255]
        .map((v) => v / 255), i * LINE_FLOATS + 4);
      this.data.set([l.dots ? 1 : 0, l.lit ? 1 : 0], i * LINE_FLOATS + 10);
    });
    this.poolAt = 0;
  }

  colorOf(n) {
    const c = this.renderer.colors;
    if (n.color) return n.color.rgb;
    if (n.type === "unresolved") return c.fillUnresolved.rgb;
    if (n.type === "tag") return c.fillTag.rgb;
    if (n.type === "attachment") return c.fillAttachment.rgb;
    return c.fill.rgb;
  }

  onScreen({ a, b }) {
    const { left, right, top, bottom } = this.renderer.viewport;
    return Math.max(a.x, b.x) > left && Math.min(a.x, b.x) < right &&
      Math.max(a.y, b.y) > top && Math.min(a.y, b.y) < bottom;
  }

  updateSparks(hover, dt, now) {
    const { geometry, items, shader } = this.glints, { sparks: amount } = this.plugin.settings;
    if (!this.sparking()) { this.sparks = []; geometry.instanceCount = 0; return; }
    if (hover !== this.sparkHover) { this.sparkHover = hover; this.sparks = []; this.poolAt = 0; }
    if (now >= this.poolAt) {
      this.poolAt = now + 250;
      this.pool = this.drawn.filter((l) => (hover ? l.a === hover || l.b === hover : this.onScreen(l)));
    }
    const pool = this.pool, wanted = pool.length === 0 ? 0 : hover
      ? Math.min(MAX_HOVER_SPARKS, pool.length)
      : Math.min(40, Math.ceil((4 + pool.length * 0.035) * amount));
    this.sparks = this.sparks.filter((s) => s.t < 1 && s.link.a.rendered && s.link.b.rendered);
    if (this.sparks.length > wanted) this.sparks.length = wanted;
    while (this.sparks.length < wanted) {
      const link = hover ? pool[this.sparks.length % pool.length] : pool[Math.floor(Math.random() * pool.length)];
      this.sparks.push({ link, t: -Math.random() * (hover ? 0.5 : 1.2) });
    }

    const dpr = this.win.devicePixelRatio, scale = this.renderer.scale / dpr, out = [];
    for (const s of this.sparks) {
      const { a, b } = s.link;
      const length = Math.hypot(b.x - a.x, b.y - a.y) * scale || 1;
      s.t += (dt * (hover ? 1.6 : 1) * 95) / Math.max(length, 70);
      if (s.t <= 0 || s.t >= 1) continue;
      const tail = s.t - Math.min(s.t, 30 / length), fade = Math.min(1, s.t * 6, (1 - s.t) * 6);
      const back = hover && b === hover; // always travel away from the hovered note
      out.push(a.x, a.y, b.x, b.y, back ? 1 - s.t : s.t, back ? 1 - tail : tail, fade);
    }
    geometry.instanceCount = out.length / SPARK_FLOATS;
    if (out.length) items.update(new Float32Array(out));
    shader.uniforms.uCurve = this.plugin.settings.curve;
    shader.uniforms.uDpr = dpr;
  }
}

module.exports = class ConstellationLines extends Plugin {
  async onload() {
    this.settings = Object.assign({}, DEFAULTS, await this.loadData());
    this.version = 0;
    this.layers = new Map();
    this.addSettingTab(new LinesSettings(this.app, this));
    this.app.workspace.onLayoutReady(async () => {
      if (!this.settings.layoutApplied && this.applyLayout()) {
        this.settings.layoutApplied = true;
        await this.saveData(this.settings);
      }
      this.sync();
    });
    this.registerEvent(this.app.workspace.on("layout-change", () => this.sync()));
    this.registerEvent(this.app.workspace.on("active-leaf-change", () => this.sync()));
  }

  onunload() {
    this.stopped = true;
    this.clear();
  }

  renderers() {
    return ["graph", "localgraph"].flatMap((t) => this.app.workspace.getLeavesOfType(t))
      .map((leaf) => leaf.view.renderer).filter(Boolean);
  }

  sync() {
    if (this.stopped) return;
    const live = new Set(this.renderers());
    for (const [r, layer] of this.layers) {
      if (!live.has(r)) { layer.destroy(); this.layers.delete(r); }
    }
    for (const r of live) {
      if (!isUsable(r)) return this.stepAside();
      if (!this.layers.has(r)) this.layers.set(r, new LineLayer(this, r));
    }
  }

  clear() {
    this.layers.forEach((layer) => layer.destroy());
    this.layers.clear();
  }

  stepAside() {
    if (this.stopped) return;
    this.stopped = true;
    this.clear();
    new Notice("Constellation Lines can't read this version of the graph, so the normal lines are back.");
  }

  async save() {
    this.version++;
    this.layers.forEach((layer) => layer.renderer.changed());
    await this.saveData(this.settings);
  }

  applyLayout() {
    const graph = this.app.internalPlugins?.getPluginById?.("graph")?.instance;
    if (!graph?.options) return false;
    const next = { ...LAYOUT };
    if (!graph.options.colorGroups?.length) {
      next.colorGroups = Object.entries(FOLDER_COLORS)
        .map(([folder, rgb]) => ({ query: `path:"${folder}/"`, color: { a: 1, rgb } }));
    }
    Object.assign(graph.options, next);
    graph.saveOptions();
    for (const leaf of this.app.workspace.getLeavesOfType("graph")) leaf.view.dataEngine?.setOptions?.(next);
    return true;
  }
};

class LinesSettings extends PluginSettingTab {
  constructor(app, plugin) {
    super(app, plugin);
    this.plugin = plugin;
  }

  display() {
    const { containerEl: el, plugin: p } = this;
    el.empty();
    const slider = (name, desc, key, max, step) =>
      new Setting(el).setName(name).setDesc(desc).addSlider((s) =>
        s.setLimits(0, max, step).setValue(p.settings[key]).setDynamicTooltip()
          .onChange((v) => { p.settings[key] = v; return p.save(); }));
    slider("Curve", "How far lines bend. 0 is straight.", "curve", 0.5, 0.02);
    slider("Line strength", "How thick lines are.", "strength", 2.5, 0.1);
    slider("Sparks", "How many sparks drift around. 0 turns them off, including on hover.", "sparks", 3, 0.25);
    new Setting(el).setName("Dotted links between folders")
      .setDesc("Links inside one folder stay solid.")
      .addToggle((t) => t.setValue(p.settings.dotted).onChange((v) => { p.settings.dotted = v; return p.save(); }));
    new Setting(el).setName("Graph layout")
      .setDesc("Puts back the original spacing. Folder colors are only added if you have none.")
      .addButton((b) => b.setButtonText("Reset layout").onClick(() =>
        new Notice(p.applyLayout() ? "Graph layout reset." : "The graph core plugin is turned off.")));
  }
}
