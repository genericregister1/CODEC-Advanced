/* CODEC Advanced standalone presentation drawing tools. No external dependencies. */
(() => {
  'use strict';

  function mount(deck) {
    // Do not install drawing controls in speaker-view receivers, embedded decks or PDF print.
    const query = new URLSearchParams(location.search);
    if (window.self !== window.top || query.has('receiver') || query.has('print-pdf')) return;
    const root = deck.getRevealElement();
    if (!root || root.querySelector('.codec-wb-toolbar')) return;

    const canvas = document.createElement('canvas');
    canvas.className = 'codec-wb-canvas';
    canvas.hidden = true;
    canvas.setAttribute('aria-hidden', 'true');
    const ctx = canvas.getContext('2d');
    if (!ctx) return;
    const toolbar = document.createElement('div');
    toolbar.className = 'codec-wb-toolbar';
    toolbar.setAttribute('role', 'group');
    toolbar.setAttribute('aria-label', 'Presentation drawing tools');
    toolbar.innerHTML = `
      <button type="button" data-wb="toggle" aria-expanded="false" title="Open drawing tools">Whiteboard</button>
      <div class="codec-wb-panel" hidden>
        <button type="button" data-wb="annotate" aria-pressed="false" title="Draw on the slide (Shift+A)">Annotate</button>
        <button type="button" data-wb="board" aria-pressed="false" title="Blank whiteboard (Shift+W)">Board</button>
        <button type="button" data-wb="done" title="Return to slide navigation (Esc)">Done</button>
        <label>Ink <select data-wb="color" aria-label="Pen colour">
          <option value="#ffdf35">Yellow</option><option value="#111827">Black</option>
          <option value="#ffffff">White</option><option value="#e53935">Red</option>
          <option value="#1685ff">Blue</option><option value="#159447">Green</option>
        </select></label>
        <label>Width <input data-wb="width" aria-label="Pen width" type="range" min="2" max="20" value="5"></label>
        <button type="button" data-wb="eraser" aria-pressed="false" title="Toggle eraser">Eraser</button>
        <button type="button" data-wb="undo" title="Undo last stroke (Ctrl+Z while drawing)">Undo</button>
        <button type="button" data-wb="clear" title="Clear current drawing surface">Clear</button>
        <button type="button" data-wb="save" title="Download current drawing as PNG (not the slide)">Save PNG</button>
        <span data-wb="status" role="status" aria-live="polite"></span>
      </div>`;
    root.append(canvas, toolbar);
    const panel = toolbar.querySelector('.codec-wb-panel');
    const control = key => toolbar.querySelector(`[data-wb="${key}"]`);
    const records = new Map(); // Per deck window, per horizontal/vertical slide. No persistence.
    const colors = { annotate: '#ffdf35', board: '#111827' };
    let mode = 'idle';
    let eraser = false;
    let pending = null;
    let overview = deck.isOverview();
    let paused = deck.isPaused();
    let key = slideKey();

    function slideKey() {
      const {h, v} = deck.getIndices();
      return `${h ?? 0}:${v ?? 0}`;
    }
    function surface() { return mode === 'board' ? 'board' : 'annotate'; }
    function strokes() {
      if (!records.has(key)) records.set(key, { annotate: [], board: [] });
      return records.get(key)[surface()];
    }
    function showPanel(open) {
      panel.hidden = !open;
      control('toggle').setAttribute('aria-expanded', String(open));
    }
    function cancelStroke() {
      if (!pending) return;
      const id = pending.id;
      pending = null;
      if (canvas.hasPointerCapture(id)) canvas.releasePointerCapture(id);
    }
    function setMode(next) {
      cancelStroke();
      mode = next;
      eraser = false;
      if (next !== 'idle') showPanel(true);
      control('color').value = colors[surface()];
      update();
    }
    function layout() {
      const bounds = root.getBoundingClientRect();
      const slide = deck.getSlidesElement().getBoundingClientRect();
      // Annotation coordinates follow Reveal's scaled slide stage; board uses the full viewport.
      const r = mode === 'board' || !slide.width || !slide.height ? bounds : slide;
      canvas.style.left = `${r.left - bounds.left}px`;
      canvas.style.top = `${r.top - bounds.top}px`;
      canvas.style.width = `${r.width}px`;
      canvas.style.height = `${r.height}px`;
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const w = Math.max(1, Math.round(r.width * dpr));
      const h = Math.max(1, Math.round(r.height * dpr));
      if (canvas.width !== w || canvas.height !== h) {
        canvas.width = w;
        canvas.height = h;
      }
      redraw();
    }
    function paint(stroke) {
      const points = stroke.points;
      const w = canvas.width, h = canvas.height;
      const line = stroke.width * Math.min(w, h);
      ctx.save();
      ctx.globalCompositeOperation = stroke.erase ? 'destination-out' : 'source-over';
      ctx.strokeStyle = ctx.fillStyle = stroke.erase ? '#000000' : stroke.color;
      ctx.lineWidth = line;
      ctx.lineCap = ctx.lineJoin = 'round';
      ctx.beginPath();
      if (points.length === 1) {
        ctx.arc(points[0].x * w, points[0].y * h, line / 2, 0, Math.PI * 2);
        ctx.fill();
      } else {
        ctx.moveTo(points[0].x * w, points[0].y * h);
        for (const p of points.slice(1)) ctx.lineTo(p.x * w, p.y * h);
        ctx.stroke();
      }
      ctx.restore();
    }
    function redraw() {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      for (const stroke of strokes()) paint(stroke);
      if (pending) paint(pending.stroke);
    }
    function update() {
      const suppressed = overview || paused;
      const active = mode !== 'idle';
      toolbar.hidden = suppressed;
      canvas.hidden = suppressed || (!active && !strokes().length);
      canvas.classList.toggle('codec-wb-active', active);
      canvas.classList.toggle('codec-wb-eraser', eraser);
      canvas.classList.toggle('codec-wb-board', mode === 'board');
      for (const k of ['annotate', 'board']) control(k).setAttribute('aria-pressed', String(mode === k));
      control('eraser').setAttribute('aria-pressed', String(eraser));
      for (const k of ['color', 'width', 'eraser', 'done']) control(k).disabled = !active;
      for (const k of ['undo', 'clear', 'save']) control(k).disabled = !strokes().length;
      control('status').textContent = mode === 'idle' ? 'Slide navigation' : (eraser ? 'Eraser' : 'Pen');
      if (!canvas.hidden) layout();
    }
    function point(event) {
      const r = canvas.getBoundingClientRect();
      const clamp = n => Math.max(0, Math.min(1, n));
      return { x: clamp((event.clientX - r.left) / r.width), y: clamp((event.clientY - r.top) / r.height) };
    }
    canvas.addEventListener('pointerdown', event => {
      if (mode === 'idle' || pending || event.button !== 0 || !event.isPrimary) return;
      event.preventDefault();
      event.stopPropagation();
      const r = canvas.getBoundingClientRect();
      const width = Number(control('width').value) * (eraser ? 3 : 1) / Math.max(1, Math.min(r.width, r.height));
      pending = { id: event.pointerId, stroke: { points: [point(event)], width, color: colors[surface()], erase: eraser } };
      canvas.setPointerCapture(event.pointerId);
      redraw();
    });
    canvas.addEventListener('pointermove', event => {
      if (!pending || event.pointerId !== pending.id) return;
      event.preventDefault();
      event.stopPropagation();
      const events = event.getCoalescedEvents?.() || [];
      for (const sample of events.length ? events : [event]) pending.stroke.points.push(point(sample));
      redraw();
    });
    canvas.addEventListener('pointerup', event => {
      if (!pending || event.pointerId !== pending.id) return;
      event.preventDefault();
      event.stopPropagation();
      const last = point(event), first = pending.stroke.points[0];
      if (pending.stroke.points.length > 1 || last.x !== first.x || last.y !== first.y) pending.stroke.points.push(last);
      strokes().push(pending.stroke);
      cancelStroke();
      update();
    });
    for (const type of ['pointercancel', 'lostpointercapture']) canvas.addEventListener(type, event => {
      if (pending && event.pointerId === pending.id) { cancelStroke(); update(); }
    });
    // Prevent touch drawing from also triggering Reveal's touch navigation.
    for (const type of ['touchstart', 'touchmove', 'touchend', 'touchcancel', 'click', 'dblclick']) {
      canvas.addEventListener(type, event => event.stopPropagation());
      toolbar.addEventListener(type, event => event.stopPropagation());
    }
    function undo() { cancelStroke(); strokes().pop(); update(); }
    function clear() {
      cancelStroke();
      if (strokes().length && window.confirm('Clear this slide’s current drawing surface?')) strokes().length = 0;
      update();
    }
    function save() {
      cancelStroke();
      if (!strokes().length) return;
      layout();
      const image = document.createElement('canvas');
      image.width = canvas.width;
      image.height = canvas.height;
      const out = image.getContext('2d');
      if (mode === 'board') { out.fillStyle = '#ffffff'; out.fillRect(0, 0, image.width, image.height); }
      out.drawImage(canvas, 0, 0);
      const filename = `${document.title.replace(/[^a-z0-9]+/gi, '-').replace(/^-|-$/g, '') || 'CODEC'}-${key.replace(':', '-')}-${surface()}.png`;
      image.toBlob(blob => {
        if (!blob) { control('status').textContent = 'PNG export failed'; return; }
        const url = URL.createObjectURL(blob);
        const link = document.createElement('a');
        link.href = url; link.download = filename;
        document.body.append(link); link.click(); link.remove();
        setTimeout(() => URL.revokeObjectURL(url), 1000);
      }, 'image/png');
    }
    toolbar.addEventListener('click', event => {
      const action = event.target.closest('button[data-wb]')?.dataset.wb;
      if (!action) return;
      if (action === 'toggle') {
        if (panel.hidden) showPanel(true);
        else { setMode('idle'); showPanel(false); }
      } else if (action === 'board' || action === 'annotate') setMode(mode === action ? 'idle' : action);
      else if (action === 'done') setMode('idle');
      else if (action === 'eraser') { eraser = !eraser; update(); }
      else if (action === 'undo') undo();
      else if (action === 'clear') clear();
      else if (action === 'save') save();
    });
    control('color').addEventListener('change', event => { colors[surface()] = event.target.value; eraser = false; update(); });
    toolbar.addEventListener('keydown', event => {
      if (event.target.matches('input, select') || [' ', 'Enter'].includes(event.key)) event.stopPropagation();
    });
    window.addEventListener('keydown', event => {
      if (overview || paused || event.isComposing || event.target?.matches?.('input,textarea,select,[contenteditable=true]')) return;
      const letter = event.key.toLowerCase();
      let action = null;
      if (event.shiftKey && !event.ctrlKey && !event.altKey && !event.metaKey && letter === 'a') action = () => setMode(mode === 'annotate' ? 'idle' : 'annotate');
      if (event.shiftKey && !event.ctrlKey && !event.altKey && !event.metaKey && letter === 'w') action = () => setMode(mode === 'board' ? 'idle' : 'board');
      if (event.key === 'Escape' && (mode !== 'idle' || !panel.hidden)) action = () => { setMode('idle'); showPanel(false); };
      if (mode !== 'idle' && (event.ctrlKey || event.metaKey) && !event.shiftKey && !event.altKey && letter === 'z') action = undo;
      if (action) { event.preventDefault(); event.stopImmediatePropagation(); if (!event.repeat) action(); }
    }, true);
    deck.on('slidechanged', () => { cancelStroke(); key = slideKey(); setMode('idle'); showPanel(false); });
    deck.on('overviewshown', () => { overview = true; setMode('idle'); showPanel(false); });
    deck.on('overviewhidden', () => { overview = false; update(); });
    deck.on('paused', () => { paused = true; setMode('idle'); showPanel(false); });
    deck.on('resumed', () => { paused = false; update(); });
    for (const event of ['resize', 'slidetransitionend']) deck.on(event, update);
    window.addEventListener('resize', update);
    document.addEventListener('fullscreenchange', update);
    if (window.ResizeObserver) new ResizeObserver(update).observe(root);
    update();
  }
  window.CodecWhiteboard = { mount };
})();
