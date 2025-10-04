// V2 UI Script
const $ = s=>document.querySelector(s);
// Elements
const fileInput = $('#file');
const dropZone = $('#drop-zone');
const browseBtn = $('#browse-btn');
const sourceWrapper = $('#source-wrapper');
const originalPreview = $('#original-preview');
const origImg = $('#orig-img');
const fileNameEl = $('#file-name');
const fileReset = $('#file-reset');

const outputFormatEl = $('#output_format');
const transparentWrapper = $('#transparent-wrapper');
const transparentEl = $('#transparent');
const fontNameEl = $('#font_name');
const fontSizeEl = $('#font_size');
const glyphColorEl = $('#glyph_color');
const glyphColorPreview = $('#glyph_color_preview');
const glyphColorMsg = $('#glyph_color_msg');
const charsetPresetEl = $('#charset_preset');
const charsetCustomEl = $('#charset_custom');
const widthEl = $('#width');
const heightEl = $('#height');
const contrastEl = $('#contrast');
const lightSchemeEl = $('#light_scheme');
const fontSample = $('#font-sample');
const convertBtn = $('#convert-btn');

const preview = $('#preview');
const zoomInner = $('#zoom-inner');
const metaEl = $('#meta');
const statusEl = $('#status');
const zoomLevelEl = $('#zoom-level');

const fullscreenBtn = $('#fullscreen-btn');
const downloadBtn = $('#download-btn');
const copyBtn = $('#copy-btn');

let light = false;

// Fullscreen overlay
const fsOverlay = $('#fs-overlay');
const fsExit = $('#fs-exit');
const fsCanvas = $('#fs-canvas');
const fsDownload = $('#fs-download');
const fsZoomLevel = $('#fs-zoom-level');
const fsZoomIn = $('#fs-zoom-in');
const fsZoomOut = $('#fs-zoom-out');
const fsZoomReset = $('#fs-zoom-reset');

// Zoom buttons
const zoomInBtn = $('#zoom-in');
const zoomOutBtn = $('#zoom-out');
const zoomResetBtn = $('#zoom-reset');

// Theme
const themeToggle = $('#theme-toggle');

let currentOutput = null; // {type, blob?, text?}
let currentFileName = null;
let baseZoom = 1; let fsZoom = 1;

// Drag & drop
['dragenter','dragover'].forEach(eName=>dropZone.addEventListener(eName, e=>{e.preventDefault();dropZone.classList.add('drag');}));
['dragleave','drop'].forEach(eName=>dropZone.addEventListener(eName, e=>{e.preventDefault(); if(eName==='dragleave') dropZone.classList.remove('drag'); }));

dropZone.addEventListener('drop', e=>{ dropZone.classList.remove('drag'); if(e.dataTransfer.files && e.dataTransfer.files[0]) { fileInput.files = e.dataTransfer.files; handleFile(); } });

browseBtn.addEventListener('click', ()=> fileInput.click());
fileInput.addEventListener('change', handleFile);

function handleFile(){
  if(!fileInput.files.length) return;
  const f = fileInput.files[0];
  clearError();
  setStatus('Image loaded', 'info');
  currentFileName = f.name.replace(/\.[^.]+$/, '') || 'output';
  const url = URL.createObjectURL(f);
  origImg.onload = ()=> URL.revokeObjectURL(url);
  origImg.src = url;
  fileNameEl.textContent = f.name;
  sourceWrapper.classList.add('hidden');
  originalPreview.classList.remove('hidden');
  convertBtn.disabled = false;
}

fileReset.addEventListener('click', ()=>{
  fileInput.value='';
  originalPreview.classList.add('hidden');
  sourceWrapper.classList.remove('hidden');
  zoomInner.innerHTML='';
  metaEl.textContent='';
  clearError();
  setStatus('Idle');
  currentOutput=null;
  convertBtn.disabled=true;
});

// Charset sync
function applyPreset(){ const opt = charsetPresetEl.selectedOptions[0]; if(!opt) return; if(charsetPresetEl.value !== 'custom'){ charsetCustomEl.value = opt.dataset.chars || ''; } }
charsetPresetEl.addEventListener('change', ()=>{ applyPreset(); persist(); });
charsetCustomEl.addEventListener('input', ()=>{ charsetPresetEl.value = 'custom'; persist(); });
applyPreset();

// Font sample
function updateFontSample(){ fontSample.style.fontFamily = fontNameEl.value? fontNameEl.value + ', var(--mono)':'var(--mono)'; fontSample.style.fontSize = (fontSizeEl.value||14)+'px'; }
fontNameEl.addEventListener('change', ()=>{ updateFontSample(); persist(); });
fontSizeEl.addEventListener('input', ()=>{ updateFontSample(); persist(); });
updateFontSample();

// Color preview & validation
function normHex(v){ if(!v) return ''; v=v.trim().replace(/^#/,''); if(/^[0-9a-fA-F]{3}$/.test(v)) v=v.split('').map(c=>c+c).join(''); if(/^[0-9a-fA-F]{6}$/.test(v)) return '#'+v.toUpperCase(); return ''; }
function showColorError(message){
  glyphColorEl.classList.add('input-error');
  if (glyphColorMsg){
    glyphColorMsg.textContent = message;
    glyphColorMsg.classList.remove('hidden');
    glyphColorMsg.classList.add('error');
  }
}
function clearColorError(){
  glyphColorEl.classList.remove('input-error');
  if (glyphColorMsg){
    glyphColorMsg.textContent = '';
    glyphColorMsg.classList.add('hidden');
    glyphColorMsg.classList.remove('error');
  }
}
function updateColor(){
  const raw = glyphColorEl.value || '';
  const normalized = normHex(raw);
  if (normalized) {
    glyphColorEl.dataset.normalized = normalized;
    glyphColorPreview.style.background = normalized;
    glyphColorEl.placeholder = normalized.replace('#', '');
    clearColorError();
  } else {
    delete glyphColorEl.dataset.normalized;
    const trimmed = raw.trim();
    if (trimmed.length === 0) {
      clearColorError();
      applyAutoGlyphColor();
    } else {
      glyphColorPreview.style.background = 'linear-gradient(45deg,#f00,#000)';
      glyphColorEl.placeholder = 'e.g. FF8800';
      showColorError('Enter a 3 or 6 digit hex color (e.g. FF8800).');
    }
  }
}
glyphColorEl.addEventListener('input', ()=>{ updateColor(); persist(); }); updateColor();

// Conditional transparent
function updateFormat(){ const fmt=outputFormatEl.value; transparentWrapper.classList.toggle('hidden', fmt!=='png'); persist(); }
outputFormatEl.addEventListener('change', updateFormat); updateFormat();
transparentEl.addEventListener('change', persist);

// Option persistence
const LS_KEY='ascii_v2_opts';
function persist(){
  try {
    const stored = collectOptions({ includeAutoColor: false });
    localStorage.setItem(LS_KEY, JSON.stringify(stored));
  } catch (_) {}
}
function restore(){ try{ const raw=localStorage.getItem(LS_KEY); if(!raw) return; const o=JSON.parse(raw);
  if(o.output_format) outputFormatEl.value=o.output_format;
  if(typeof o.transparent==='boolean') transparentEl.checked=o.transparent;
  if(o.font_name) fontNameEl.value=o.font_name;
  if(o.font_size) fontSizeEl.value=o.font_size;
  if(o.glyph_color){ glyphColorEl.value=o.glyph_color.replace(/^#/,''); glyphColorEl.dataset.normalized=o.glyph_color; }
  if(o.width) widthEl.value=o.width; if(o.height) heightEl.value=o.height;
  if(o.charset){ charsetCustomEl.value=o.charset; charsetPresetEl.value='custom'; }
  if(o.contrast) contrastEl.value=o.contrast; if(o.light_scheme) lightSchemeEl.value=o.light_scheme;
  updateColor(); updateFormat(); updateFontSample(); }catch(_){} }
restore();
[outputFormatEl,transparentEl,fontNameEl,fontSizeEl,glyphColorEl,widthEl,heightEl,charsetPresetEl,charsetCustomEl,contrastEl,lightSchemeEl].forEach(el=>{ el.addEventListener('change', persist); el.addEventListener('input', persist); });

// Theme toggle + glyph auto color
const THEME_KEY = 'ascii_v2_theme';
const AUTO_COLOR_DARK = '#D8D8D8';
const AUTO_COLOR_LIGHT = '#222222';
light = (localStorage.getItem(THEME_KEY) || 'dark') === 'light';

function userProvidedGlyph(){ return !!glyphColorEl.dataset.normalized; }
function getAutoGlyphColor(){ return light ? AUTO_COLOR_LIGHT : AUTO_COLOR_DARK; }
function applyAutoGlyphColor(){
  if (userProvidedGlyph()) return;
  const auto = getAutoGlyphColor();
  glyphColorPreview.style.background = auto;
  glyphColorEl.placeholder = auto.replace('#', '');
  clearColorError();
}

function applyTheme(){
  document.body.classList.toggle('light', light);
  localStorage.setItem(THEME_KEY, light ? 'light' : 'dark');
  applyAutoGlyphColor();
}

applyTheme();
themeToggle.addEventListener('click', ()=>{ light = !light; applyTheme(); });

// Collect options for API
function collectOptions({ includeAutoColor = true } = {}){
  const o = {
    output_format: outputFormatEl.value,
    contrast: contrastEl.value,
    light_scheme: lightSchemeEl.value,
  };
  if (widthEl.value) o.width = parseInt(widthEl.value, 10);
  if (heightEl.value) o.height = parseInt(heightEl.value, 10);
  if (transparentEl.checked && outputFormatEl.value === 'png') o.transparent = true;
  if (charsetCustomEl.value) o.charset = charsetCustomEl.value;
  if (fontNameEl.value) o.font_name = fontNameEl.value;
  if (fontSizeEl.value) o.font_size = parseInt(fontSizeEl.value, 10);

  const manualColor = glyphColorEl.dataset.normalized;
  if (manualColor) {
    o.glyph_color = manualColor;
  } else if (includeAutoColor) {
    o.glyph_color = getAutoGlyphColor();
  }
  return o;
}

// Convert
convertBtn.addEventListener('click', doConvert);
async function parseErrorResponse(res){
  const fallback = `${res.status} ${res.statusText}`.trim();
  const text = await res.text();
  if (!text) return fallback;
  try {
    const payload = JSON.parse(text);
    if (Array.isArray(payload?.detail)) {
      return payload.detail.map(part => part.msg || part.detail || JSON.stringify(part)).join(' | ');
    }
    if (typeof payload?.detail === 'string') return payload.detail;
    if (payload?.error) return String(payload.error);
    if (payload?.message) return String(payload.message);
  } catch (_) {
    // fall through
  }
  return text;
}

async function doConvert(){
  if (!fileInput.files.length) return;
  clearError();
  setStatus('Converting...', 'info');
  disableUI(true);
  try {
    const fd = new FormData();
    fd.append('file', fileInput.files[0]);
    fd.append('options', JSON.stringify(collectOptions()));
    const res = await fetch('/api/convert', { method: 'POST', body: fd });
    if (!res.ok) {
      const errMsg = await parseErrorResponse(res);
      throw new Error(errMsg);
    }

    const fmt = outputFormatEl.value;
    if (fmt === 'png') {
      const blob = await res.blob();
      currentOutput = { type: 'png', blob };
      renderPNG(blob);
    } else {
      const data = await res.json();
      const content = data.data;
      currentOutput = { type: fmt, text: content };
      if (fmt === 'html') {
        renderHTML(content);
      } else {
        renderText(content);
      }
    }

    readMeta(res.headers);
    enableActions();
    setStatus('Done', 'success');
  } catch (e) {
    console.error(e);
    showError(e.message || 'Conversion failed');
  } finally {
    disableUI(false);
  }
}

function renderPNG(blob){ zoomInner.innerHTML=''; const img=document.createElement('img'); img.src=URL.createObjectURL(blob); img.onload=()=>URL.revokeObjectURL(img.src); zoomInner.appendChild(img); }
function renderText(text){ zoomInner.innerHTML=''; const pre=document.createElement('pre'); pre.textContent=text; zoomInner.appendChild(pre); }
function renderHTML(html){ zoomInner.innerHTML=''; // Wrap in a pre-like container preserving spacing
 const container=document.createElement('div'); container.className='html-output'; container.innerHTML=html; zoomInner.appendChild(container); }

function readMeta(h){ const c=h.get('X-Cols'); const r=h.get('X-Rows'); metaEl.textContent = (c&&r)?`Size: ${c} cols × ${r} rows`:''; }

function enableActions(){
  fullscreenBtn.disabled = false;
  downloadBtn.disabled = false;
  copyBtn.disabled = currentOutput.type === 'png';
  clearError();
}

function setStatus(message, level = 'info'){
  statusEl.textContent = message;
  statusEl.classList.remove('error', 'success');
  if (level === 'error') {
    statusEl.classList.add('error');
  } else if (level === 'success') {
    statusEl.classList.add('success');
  }
}

function disableUI(flag){
  convertBtn.disabled = flag || !fileInput.files.length;
}

function clearError(){
  preview.classList.remove('has-error');
  const banner = preview.querySelector('.error-banner');
  if (banner) banner.remove();
}

function showError(message){
  const text = message || 'Conversion failed';
  preview.classList.add('has-error');
  let banner = preview.querySelector('.error-banner');
  if (!banner){
    banner = document.createElement('div');
    banner.className = 'error-banner';
    preview.appendChild(banner);
  }
  banner.textContent = text;
  setStatus(`Error: ${text}`, 'error');
}

// Download / Copy
function downloadCurrent(){ if(!currentOutput) return; let ext=currentOutput.type==='png'?'png':(currentOutput.type==='html'?'html':'txt'); const a=document.createElement('a'); a.download=`${currentFileName||'output'}_ascii.${ext}`; if(currentOutput.type==='png'){ a.href=URL.createObjectURL(currentOutput.blob); a.onclick=()=>setTimeout(()=>URL.revokeObjectURL(a.href),1500);} else { const blob=new Blob([currentOutput.text], {type: currentOutput.type==='html'?'text/html':'text/plain'}); a.href=URL.createObjectURL(blob); a.onclick=()=>setTimeout(()=>URL.revokeObjectURL(a.href),1500);} document.body.appendChild(a); a.click(); a.remove(); }

downloadBtn.addEventListener('click', downloadCurrent);
copyBtn.addEventListener('click', ()=>{
  if (!currentOutput || currentOutput.type === 'png') return;
  navigator.clipboard.writeText(currentOutput.text).then(()=> setStatus('Copied', 'success'));
});

// Zoom (main)
function clamp(z){ return Math.min(6, Math.max(.1, z)); }
function applyZoom(){ zoomInner.style.transform=`scale(${baseZoom})`; zoomInner.style.transformOrigin='top left'; zoomLevelEl.textContent = Math.round(baseZoom*100)+'%'; }
zoomInBtn.addEventListener('click', ()=>{ baseZoom=clamp(baseZoom*1.1); applyZoom();});
zoomOutBtn.addEventListener('click', ()=>{ baseZoom=clamp(baseZoom/1.1); applyZoom();});
zoomResetBtn.addEventListener('click', ()=>{ baseZoom=1; applyZoom();});
applyZoom();

// Fullscreen
function applyFsZoom(){ fsCanvas.style.transform=`scale(${fsZoom})`; fsCanvas.style.transformOrigin='top left'; fsZoomLevel.textContent=Math.round(fsZoom*100)+'%'; }
function openFullscreen(){ if(!currentOutput) return; fsOverlay.classList.remove('hidden'); fsCanvas.innerHTML=''; if(currentOutput.type==='png'){ const img=document.createElement('img'); img.src=URL.createObjectURL(currentOutput.blob); img.onload=()=>URL.revokeObjectURL(img.src); fsCanvas.appendChild(img);} else { const pre=document.createElement('pre'); pre.textContent=currentOutput.text; fsCanvas.appendChild(pre);} fsZoom=baseZoom; applyFsZoom(); fsOverlay.focus(); }
function closeFullscreen(){ fsOverlay.classList.add('hidden'); }
fullscreenBtn.addEventListener('click', openFullscreen); fsExit.addEventListener('click', closeFullscreen);
fsDownload.addEventListener('click', downloadCurrent);
fsZoomIn.addEventListener('click', ()=>{ fsZoom=clamp(fsZoom*1.1); applyFsZoom();});
fsZoomOut.addEventListener('click', ()=>{ fsZoom=clamp(fsZoom/1.1); applyFsZoom();});
fsZoomReset.addEventListener('click', ()=>{ fsZoom=1; applyFsZoom();});

document.addEventListener('keydown', e=>{ if(e.key==='Escape' && !fsOverlay.classList.contains('hidden')) closeFullscreen(); });
fsOverlay.addEventListener('keydown', e=>{ if(e.key==='+' || (e.key==='='&&e.shiftKey)){ fsZoom=clamp(fsZoom*1.1); applyFsZoom(); } else if(e.key==='-'){ fsZoom=clamp(fsZoom/1.1); applyFsZoom(); } else if(e.key==='0'){ fsZoom=1; applyFsZoom(); } });

// Expose for debugging
window.__asciiV2 = { collectOptions };
