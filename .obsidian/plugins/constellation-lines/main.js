/* Constellation Lines: draws the graph's links on two canvases placed behind Obsidian's own graph.
   The renderer it reads (positions, zoom, hovered note) is not a public API. If an Obsidian update
   changes it, the plugin steps aside and the normal lines come back. */
"use strict";
const { Plugin, PluginSettingTab, Setting, Notice } = require("obsidian");

const HOST = "constellation-lines-host";
const LAYER = "constellation-lines-layer";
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

const MANY_LINKS = 4000; // past this, blended colors are drawn flat to stay smooth
const MAX_HOVER_SPARKS = 60;
const FRAME_MS = 1000 / 40;

const topFolder = (id) => (id.includes("/") ? id.slice(0, id.indexOf("/")) : "");
const rgba = (rgb, a) => `rgba(${(rgb >> 16) & 255},${(rgb >> 8) & 255},${rgb & 255},${a})`;
const mix = (a, b) => (((a >> 1) & 0x7f7f7f) + ((b >> 1) & 0x7f7f7f));
const isUsable = (r) =>
  !!r && Array.isArray(r.nodes) && Array.isArray(r.links) && !!r.containerEl && !!r.colors &&
  [r.scale, r.panX, r.panY, r.width, r.height].every(Number.isFinite);

class LineLayer {
  constructor(plugin, renderer) {
    this.plugin = plugin;
    this.renderer = renderer;
    this.host = renderer.containerEl;
    this.win = this.host.ownerDocument.defaultView;
    this.lines = this.addCanvas();
    this.glints = this.addCanvas();
    this.host.classList.add(HOST);
    this.sparks = [];
    this.drawnKey = "";
    this.last = 0;
    this.still = this.win.matchMedia("(prefers-reduced-motion: reduce)");
    this.tick = this.tick.bind(this);
    this.frame = this.win.requestAnimationFrame(this.tick);
  }

  addCanvas() {
    const c = this.host.ownerDocument.createElement("canvas");
    c.className = LAYER;
    this.host.prepend(c);
    return c.getContext("2d");
  }

  destroy() {
    this.win.cancelAnimationFrame(this.frame);
    this.lines.canvas.remove();
    this.glints.canvas.remove();
    this.host.classList.remove(HOST);
    this.renderer.testCSS?.(); // rereads the theme, which brings the normal lines back
  }

  tick(now) {
    this.frame = this.win.requestAnimationFrame(this.tick);
    const dt = now - this.last;
    if (dt < FRAME_MS - 2 || !this.host.offsetParent) return;
    this.last = now;
    if (!isUsable(this.renderer)) return this.plugin.stepAside();
    try {
      this.draw(Math.min(dt, 100) / 1000);
    } catch (e) {
      console.error("Constellation Lines:", e);
      this.plugin.stepAside();
    }
  }

  draw(dt) {
    const r = this.renderer;
    const dpr = this.win.devicePixelRatio;
    const w = Math.round(r.width * dpr), h = Math.round(r.height * dpr);
    this.hideNativeLines();
    const hover = r.getHighlightNode?.() ?? null;
    const key = this.stateKey(w, h, hover);
    if (key !== this.drawnKey) {
      this.drawnKey = key;
      for (const c of [this.lines.canvas, this.glints.canvas]) {
        if (c.width !== w || c.height !== h) { c.width = w; c.height = h; }
      }
      this.drawLines(w, h, dpr, hover);
    }
    this.drawSparks(w, h, dpr, hover, dt);
  }

  // Obsidian reloads these colors on every theme change, so this is checked each frame.
  hideNativeLines() {
    const { line, lineHighlight } = this.renderer.colors;
    if (line.a === 0 && lineHighlight.a === 0) return;
    line.a = lineHighlight.a = 0;
    this.renderer.changed();
  }

  // Lines are only redrawn when something they depend on has changed.
  stateKey(w, h, hover) {
    const r = this.renderer;
    let sum = 0;
    r.nodes.forEach((n, i) => {
      sum = (sum * 31 + n.x * 7 + n.y * 13 + (n.rendered ? 1 : 0) + (n.color ? n.color.rgb : 0) + i) % 1e12;
    });
    return [w, h, r.scale, r.panX, r.panY, r.links.length, r.nodeScale, r.fLineSizeMult, r.colors.fill.rgb,
      hover ? hover.id : "", this.plugin.version, sum].join();
  }

  colorOf(n) {
    const c = this.renderer.colors;
    if (n.color) return n.color.rgb;
    if (n.type === "unresolved") return c.fillUnresolved.rgb;
    if (n.type === "tag") return c.fillTag.rgb;
    if (n.type === "attachment") return c.fillAttachment.rgb;
    return c.fill.rgb;
  }

  // Curve from the busier note to the quieter one, so links fan out of hubs the same way.
  curve(link) {
    const r = this.renderer;
    let a = link.source, b = link.target;
    if (b.weight > a.weight || (b.weight === a.weight && b.id < a.id)) [a, b] = [b, a];
    const ax = a.x * r.scale + r.panX, ay = a.y * r.scale + r.panY;
    const bx = b.x * r.scale + r.panX, by = b.y * r.scale + r.panY;
    const k = this.plugin.settings.curve;
    return { a, b, ax, ay, bx, by, cx: (ax + bx) / 2 - (by - ay) * k, cy: (ay + by) / 2 + (bx - ax) * k };
  }

  drawLines(w, h, dpr, hover) {
    const r = this.renderer, c = this.lines, { strength, dotted } = this.plugin.settings;
    c.clearRect(0, 0, w, h);
    c.lineCap = "round";
    const width = 1.9 * r.fLineSizeMult * strength * dpr;
    const flat = r.links.length > MANY_LINKS;
    const batches = new Map();
    this.visible = [];

    const stroke = (style, dots, lit, path) => {
      c.strokeStyle = style;
      c.lineWidth = width * (dots ? 1.45 : 1) * (lit ? 1.35 : 1);
      c.setLineDash(dots ? [0.01, c.lineWidth * 2.9] : []);
      c.stroke(path);
    };

    for (const link of r.links) {
      const { source: s, target: t } = link;
      if (!s.rendered || !t.rendered || s === t) continue;
      if (Object.hasOwn(s.reverse, t.id) && s.id.localeCompare(t.id) < 0) continue; // drawn once per pair
      const q = this.curve(link);
      if (Math.max(q.ax, q.bx, q.cx) < 0 || Math.min(q.ax, q.bx, q.cx) > w ||
          Math.max(q.ay, q.by, q.cy) < 0 || Math.min(q.ay, q.by, q.cy) > h) continue;
      this.visible.push(link);

      const lit = hover && (s === hover || t === hover);
      const dots = dotted && (topFolder(s.id) !== topFolder(t.id) || s.type === "unresolved" || t.type === "unresolved");
      const alpha = hover ? (lit ? 1 : 0.12) : dots ? 0.9 : 0.72;
      const from = this.colorOf(q.a), to = this.colorOf(q.b);
      if (from !== to && !flat) {
        const path = new Path2D();
        path.moveTo(q.ax, q.ay);
        path.quadraticCurveTo(q.cx, q.cy, q.bx, q.by);
        const blend = c.createLinearGradient(q.ax, q.ay, q.bx, q.by);
        blend.addColorStop(0, rgba(from, alpha));
        blend.addColorStop(1, rgba(to, alpha));
        stroke(blend, dots, lit, path);
        continue;
      }
      const style = rgba(from === to ? from : mix(from, to), alpha);
      const id = style + dots + !!lit;
      let batch = batches.get(id);
      if (!batch) batches.set(id, (batch = { style, dots, lit, path: new Path2D() }));
      batch.path.moveTo(q.ax, q.ay);
      batch.path.quadraticCurveTo(q.cx, q.cy, q.bx, q.by);
    }
    for (const b of batches.values()) stroke(b.style, b.dots, b.lit, b.path);
  }

  drawSparks(w, h, dpr, hover, dt) {
    const c = this.glints, amount = this.plugin.settings.sparks;
    c.clearRect(0, 0, w, h);
    if (!amount || this.still.matches || !this.visible?.length) { this.sparks = []; return; }

    if (hover !== this.sparkHover) { this.sparkHover = hover; this.sparks = []; }
    const pool = hover ? this.visible.filter((l) => l.source === hover || l.target === hover) : this.visible;
    const wanted = pool.length === 0 ? 0 : hover
      ? Math.min(MAX_HOVER_SPARKS, pool.length)
      : Math.min(40, Math.ceil((4 + pool.length * 0.035) * amount));
    this.sparks = this.sparks.filter((s) => s.t < 1 && s.link.source.rendered && s.link.target.rendered);
    if (this.sparks.length > wanted) this.sparks.length = wanted;
    while (this.sparks.length < wanted) {
      const link = hover ? pool[this.sparks.length % pool.length] : pool[Math.floor(Math.random() * pool.length)];
      this.sparks.push({ link, t: -Math.random() * (hover ? 0.5 : 1.2) });
    }

    c.lineCap = "round";
    for (const s of this.sparks) {
      const q = this.curve(s.link);
      const length = Math.hypot(q.bx - q.ax, q.by - q.ay) || 1;
      s.t += (dt * (hover ? 1.6 : 1) * 95 * dpr) / Math.max(length, 70 * dpr);
      if (s.t <= 0 || s.t >= 1) continue;
      const back = hover && q.b === hover; // always travel away from the hovered note
      const at = (t) => {
        const u = back ? 1 - t : t, v = 1 - u;
        return [v * v * q.ax + 2 * v * u * q.cx + u * u * q.bx, v * v * q.ay + 2 * v * u * q.cy + u * u * q.by];
      };
      const fade = Math.min(1, s.t * 6, (1 - s.t) * 6);
      const tail = Math.min(s.t, (30 * dpr) / length);
      let [px, py] = at(s.t - tail);
      for (let i = 1; i <= 6; i++) {
        const [x, y] = at(s.t - tail + (tail * i) / 6);
        c.strokeStyle = `rgba(255,240,205,${(fade * i * i) / 40})`;
        c.lineWidth = 2.1 * dpr;
        c.beginPath(); c.moveTo(px, py); c.lineTo(x, y); c.stroke();
        [px, py] = [x, y];
      }
      for (const [radius, a] of [[6, 0.12], [3.6, 0.25], [1.9, 1]]) {
        c.fillStyle = `rgba(255,244,216,${a * fade})`;
        c.beginPath(); c.arc(px, py, radius * dpr, 0, 7); c.fill();
      }
    }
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
