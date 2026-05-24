"""FastAPI server for Crucible — Alchemy element combiner."""
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

REACTIONS = [
    ("Water", "Fire", "Steam"),
    ("Earth", "Fire", "Lava"),
    ("Water", "Earth", "Plant"),
    ("Air", "Fire", "Energy"),
    ("Air", "Water", "Mist"),
    ("Air", "Earth", "Dust"),
    ("Steam", "Air", "Cloud"),
    ("Lava", "Water", "Stone"),
    ("Lava", "Air", "Obsidian"),
    ("Plant", "Fire", "Tobacco"),
    ("Plant", "Water", "Swamp"),
    ("Plant", "Earth", "Tree"),
    ("Energy", "Water", "Electricity"),
    ("Energy", "Earth", "Crystal"),
    ("Energy", "Air", "Lightning"),
    ("Mist", "Fire", "Rainbow"),
    ("Mist", "Earth", "Fog"),
    ("Dust", "Fire", "Gunpowder"),
    ("Dust", "Water", "Mud"),
    ("Stone", "Fire", "Metal"),
    ("Stone", "Air", "Sand"),
    ("Obsidian", "Fire", "Glass"),
    ("Cloud", "Water", "Rain"),
    ("Cloud", "Earth", "Volcano"),
    ("Cloud", "Fire", "Storm"),
    ("Swamp", "Fire", "Sulfur"),
    ("Tree", "Fire", "Charcoal"),
    ("Tree", "Air", "Leaf"),
    ("Metal", "Fire", "Gold"),
    ("Metal", "Water", "Rust"),
    ("Sand", "Fire", "Glass"),
    ("Electricity", "Metal", "Magnet"),
    ("Lightning", "Sand", "Fulgurite"),
    ("Crystal", "Energy", "Prism"),
    ("Rain", "Sun", "Rainbow"),
    ("Mud", "Fire", "Brick"),
    ("Gunpowder", "Fire", "Explosion"),
    ("Gold", "Crystal", "PhilosophersStone"),
    ("Lightning", "Water", "Hydrogen"),
    ("Rainbow", "Crystal", "Aether"),
    ("Storm", "Earth", "Earthquake"),
    ("Volcano", "Water", "Island"),
    ("Fog", "Fire", "Ghost"),
    ("Brick", "Earth", "Wall"),
    ("Sulfur", "Fire", "Hellfire"),
    ("Charcoal", "Energy", "Diamond"),
    ("Leaf", "Water", "Herb"),
    ("Rust", "Fire", "Blood"),
    ("Magnet", "Air", "Compass"),
    ("Aether", "PhilosophersStone", "Elixir"),
]

BASE_ELEMENTS = ["Water", "Fire", "Earth", "Air"]

ELEMENT_COLORS = {
    "Water": "#00bfff", "Fire": "#ff4500", "Earth": "#8b4513", "Air": "#e0e0e0",
    "Steam": "#dcdcdc", "Lava": "#ff6600", "Plant": "#228b22", "Energy": "#ffff00",
    "Mist": "#b0c4de", "Dust": "#c2b280", "Cloud": "#f0f0f0", "Stone": "#808080",
    "Obsidian": "#1a1a2e", "Tobacco": "#6b4226", "Swamp": "#2e4a2e", "Tree": "#2d5a27",
    "Electricity": "#00ffff", "Crystal": "#e0b0ff", "Lightning": "#fffacd",
    "Rainbow": "#ff69b4", "Fog": "#c0c0c0", "Gunpowder": "#333333", "Mud": "#5c4033",
    "Metal": "#a8a8a8", "Sand": "#f4e4bc", "Glass": "#add8e6", "Rain": "#4682b4",
    "Volcano": "#8b0000", "Storm": "#4a4a6a", "Sulfur": "#e8e832", "Charcoal": "#1a1a1a",
    "Leaf": "#32cd32", "Gold": "#ffd700", "Rust": "#b7410e", "Magnet": "#708090",
    "Fulgurite": "#daa520", "Prism": "#ff77ff", "Brick": "#cb4154", "Explosion": "#ff0000",
    "PhilosophersStone": "#ff1493", "Hydrogen": "#87cefa", "Aether": "#c8a2ff",
    "Earthquake": "#8b6914", "Island": "#3cb371", "Ghost": "#e8e8f0", "Wall": "#d2b48c",
    "Hellfire": "#cc0000", "Diamond": "#b9f2ff", "Herb": "#3cb371",
    "Blood": "#8a0303", "Compass": "#cd853f", "Elixir": "#7cfc00",
    "Sun": "#ffa500",
}

# Add Sun as discoverable
REACTIONS_EXTRA = [("Fire", "Energy", "Sun")]

ALL_REACTIONS = REACTIONS + REACTIONS_EXTRA

def get_html():
    import json
    reactions_json = json.dumps(ALL_REACTIONS)
    colors_json = json.dumps(ELEMENT_COLORS)
    base_json = json.dumps(BASE_ELEMENTS)
    return HTML_PAGE.replace("__REACTIONS__", reactions_json).replace("__COLORS__", colors_json).replace("__BASE__", base_json)

app = FastAPI(title="Crucible", description="Alchemy element combiner with reaction discovery")

@app.get("/", response_class=HTMLResponse)
async def root():
    return get_html()

HTML_PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="Crucible — Alchemy element combiner with reaction discovery">
<title>Crucible — Alchemy Element Combiner</title>
<style>
/* ===== RESET & BASE ===== */
*, *::before, *::after { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 100%; height: 100%; overflow: hidden; }
body {
    background: #0a0a0a;
    color: #e0d6c0;
    font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif;
    display: flex; flex-direction: column; align-items: center;
    user-select: none;
}
/* ===== HEADER ===== */
.header {
    width: 100%; padding: 12px 24px;
    background: linear-gradient(180deg, #1a1200 0%, #0a0a0a 100%);
    border-bottom: 1px solid #ffd70033;
    display: flex; align-items: center; justify-content: space-between;
    z-index: 10;
}
.header h1 {
    font-size: 1.6rem; color: #ffd700;
    text-shadow: 0 0 12px #ffd70088, 0 0 24px #ffd70044;
    letter-spacing: 2px;
}
.header .subtitle { font-size: 0.8rem; color: #a09060; margin-left: 12px; }
/* ===== PROGRESS BAR ===== */
.progress-container {
    width: 260px; display: flex; flex-direction: column; align-items: flex-end;
}
.progress-label { font-size: 0.75rem; color: #ffd700; margin-bottom: 4px; }
.progress-bar-outer {
    width: 100%; height: 10px; background: #1a1a1a; border-radius: 5px;
    border: 1px solid #ffd70044; overflow: hidden;
}
.progress-bar-inner {
    height: 100%; width: 0%; border-radius: 5px;
    background: linear-gradient(90deg, #ff6b35, #ffd700);
    transition: width 0.5s ease;
}
/* ===== HINT PANEL ===== */
.hint-toggle {
    background: none; border: 1px solid #ffd70066; color: #ffd700;
    padding: 6px 14px; border-radius: 6px; cursor: pointer; font-size: 0.8rem;
    transition: all 0.3s;
}
.hint-toggle:hover { background: #ffd70022; }
.hint-panel {
    position: fixed; right: 16px; top: 80px; width: 280px; max-height: 60vh;
    overflow-y: auto; background: #111111ee; border: 1px solid #ffd70044;
    border-radius: 10px; padding: 16px; display: none; z-index: 100;
}
.hint-panel.visible { display: block; }
.hint-panel h3 { color: #ffd700; font-size: 0.9rem; margin-bottom: 10px; }
.hint-item { font-size: 0.8rem; color: #a09060; padding: 3px 0; }
.hint-item .q { color: #ff6b35; font-weight: bold; }
/* ===== MAIN LAYOUT ===== */
.main {
    flex: 1; width: 100%; display: flex; align-items: center; justify-content: center;
    position: relative; overflow: hidden;
}
/* ===== BACKGROUND PARTICLES ===== */
.bg-particle {
    position: absolute; border-radius: 50%; pointer-events: none;
    animation: floatParticle 6s ease-in-out infinite;
}
@keyframes floatParticle {
    0%, 100% { transform: translateY(0) scale(1); opacity: 0.3; }
    50% { transform: translateY(-30px) scale(1.2); opacity: 0.7; }
}
/* ===== ELEMENT GRID ===== */
.element-grid {
    display: flex; flex-wrap: wrap; gap: 12px; max-width: 600px;
    justify-content: center; align-items: center;
    padding: 20px;
}
.element-orb {
    width: 70px; height: 70px; border-radius: 50%; cursor: grab;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.65rem; font-weight: bold; text-align: center;
    text-shadow: 0 0 6px rgba(0,0,0,0.8);
    position: relative; transition: transform 0.3s, box-shadow 0.3s;
    border: 2px solid rgba(255,215,0,0.3);
    animation: orbFloat 3s ease-in-out infinite;
    color: #fff; line-height: 1.1; padding: 4px;
}
.element-orb:hover {
    transform: scale(1.15);
    box-shadow: 0 0 20px rgba(255,215,0,0.6);
}
.element-orb:active { cursor: grabbing; }
.element-orb.dragging { opacity: 0.5; transform: scale(0.9); }
@keyframes orbFloat {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-6px); }
}
/* ===== CAULDRON / CRUCIBLE ===== */
.crucible-area {
    display: flex; flex-direction: column; align-items: center; gap: 16px;
}
.cauldron {
    width: 180px; height: 180px; border-radius: 50%;
    background: radial-gradient(circle at 40% 35%, #2a1a00, #0d0800);
    border: 3px solid #ff6b3566;
    box-shadow: 0 0 40px #ff6b3544, inset 0 0 60px #ff6b3522;
    display: flex; align-items: center; justify-content: center;
    position: relative; transition: box-shadow 0.3s;
    font-size: 0.9rem; color: #ff6b35aa;
}
.cauldron.drag-over {
    box-shadow: 0 0 60px #ff6b3588, inset 0 0 80px #ff6b3544;
    border-color: #ff6b35;
}
.cauldron.active {
    animation: cauldronBub 0.6s ease-in-out 3;
}
@keyframes cauldronBub {
    0%, 100% { box-shadow: 0 0 40px #ff6b3544, inset 0 0 60px #ff6b3522; }
    50% { box-shadow: 0 0 80px #ff6b35aa, inset 0 0 100px #ff6b3566; transform: scale(1.05); }
}
.cauldron-slots {
    display: flex; gap: 8px; align-items: center;
    font-size: 0.85rem; color: #ffd700; min-height: 30px;
}
.cauldron-slot {
    padding: 4px 12px; border: 1px dashed #ffd70066; border-radius: 8px;
    min-width: 60px; text-align: center; color: #ffd700aa;
}
.cauldron-slot.filled { border-style: solid; color: #ffd700; border-color: #ffd700; }
/* ===== RESULT DISPLAY ===== */
.result-display {
    min-height: 40px; display: flex; align-items: center; justify-content: center;
    gap: 8px; font-size: 1rem;
}
.result-orb {
    width: 50px; height: 50px; border-radius: 50%; display: flex;
    align-items: center; justify-content: center; font-size: 0.6rem;
    font-weight: bold; color: #fff; border: 2px solid #ffd700;
    animation: resultPop 0.5s ease-out;
    box-shadow: 0 0 20px rgba(255,215,0,0.5);
}
@keyframes resultPop {
    0% { transform: scale(0); opacity: 0; }
    60% { transform: scale(1.3); }
    100% { transform: scale(1); opacity: 1; }
}
/* ===== DISCOVERY TOAST ===== */
.discovery-toast {
    position: fixed; top: 80px; left: 50%; transform: translateX(-50%);
    background: linear-gradient(135deg, #1a1200, #2a1800);
    border: 2px solid #ffd700; border-radius: 12px; padding: 12px 28px;
    color: #ffd700; font-size: 1.1rem; font-weight: bold;
    text-shadow: 0 0 10px #ffd70088;
    box-shadow: 0 0 30px #ffd70044;
    animation: toastIn 0.4s ease-out, toastOut 0.4s ease-in 2s forwards;
    z-index: 200; pointer-events: none;
}
@keyframes toastIn { from { transform: translateX(-50%) translateY(-30px); opacity: 0; } }
@keyframes toastOut { to { transform: translateX(-50%) translateY(-20px); opacity: 0; } }
/* ===== SPARKLE BURST ===== */
.sparkle {
    position: fixed; width: 6px; height: 6px; border-radius: 50%;
    pointer-events: none; z-index: 150;
    animation: sparkleAnim 0.8s ease-out forwards;
}
@keyframes sparkleAnim {
    0% { transform: translate(0,0) scale(1); opacity: 1; }
    100% { transform: translate(var(--dx), var(--dy)) scale(0); opacity: 0; }
}
/* ===== CLEAR BUTTON ===== */
.clear-btn {
    background: none; border: 1px solid #ff6b3566; color: #ff6b35;
    padding: 6px 16px; border-radius: 8px; cursor: pointer; font-size: 0.8rem;
    transition: all 0.3s;
}
.clear-btn:hover { background: #ff6b3522; border-color: #ff6b35; }
/* ===== DISCOVERY LOG ===== */
.discovery-log {
    position: fixed; bottom: 12px; left: 12px; max-height: 200px;
    overflow-y: auto; font-size: 0.7rem; color: #a09060;
    background: #0a0a0acc; padding: 10px; border-radius: 8px;
    border: 1px solid #ffd70022; width: 220px;
}
.discovery-log h4 { color: #ffd700; margin-bottom: 6px; font-size: 0.8rem; }
.log-entry { padding: 2px 0; border-bottom: 1px solid #ffffff11; }
/* ===== BUBBLE PARTICLES ===== */
.bubble {
    position: absolute; border-radius: 50%;
    background: radial-gradient(circle at 30% 30%, #ff6b35aa, #ff6b3500);
    animation: bubbleUp 1.2s ease-out forwards;
    pointer-events: none;
}
@keyframes bubbleUp {
    0% { transform: translateY(0) scale(0.5); opacity: 0.8; }
    100% { transform: translateY(-120px) scale(0); opacity: 0; }
}
/* ===== SCROLLBAR ===== */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: #ffd70044; border-radius: 3px; }
</style>
</head>
<body>

<!-- HEADER -->
<div class="header">
    <div style="display:flex;align-items:baseline;">
        <h1>&#9876; CRUCIBLE</h1>
        <span class="subtitle">Alchemy Element Combiner</span>
    </div>
    <div class="progress-container">
        <span class="progress-label" id="progressLabel">0 / 51 discovered (0%)</span>
        <div class="progress-bar-outer">
            <div class="progress-bar-inner" id="progressBar"></div>
        </div>
    </div>
    <button class="hint-toggle" id="hintBtn" onclick="toggleHints()">&#10068; Hints</button>
</div>

<!-- HINT PANEL -->
<div class="hint-panel" id="hintPanel">
    <h3>&#128161; Undiscovered Combinations</h3>
    <div id="hintList"></div>
</div>

<!-- MAIN -->
<div class="main" id="mainArea">
    <div style="display:flex;align-items:center;gap:60px;">
        <!-- ELEMENT GRID -->
        <div class="element-grid" id="elementGrid"></div>
        <!-- CAULDRON -->
        <div class="crucible-area">
            <div class="cauldron" id="cauldron"
                 ondragover="onDragOver(event)" ondragleave="onDragLeave(event)" ondrop="onDrop(event)">
                <span style="font-size:2.5rem;">&#9876;</span>
            </div>
            <div class="cauldron-slots">
                <div class="cauldron-slot" id="slot1">drop here</div>
                <span style="color:#ff6b35;">+</span>
                <div class="cauldron-slot" id="slot2">drop here</div>
            </div>
            <div class="result-display" id="resultDisplay"></div>
            <button class="clear-btn" onclick="clearCauldron()">&#10006; Clear</button>
        </div>
    </div>
</div>

<!-- DISCOVERY LOG -->
<div class="discovery-log" id="discoveryLog">
    <h4>&#128214; Discovery Log</h4>
</div>

<script>
// ===== DATA =====
const REACTIONS = __REACTIONS__;
const ELEMENT_COLORS = __COLORS__;
const BASE_ELEMENTS = __BASE__;

// ===== STATE =====
let discovered = new Set(BASE_ELEMENTS);
let knownReactions = new Set();
let slotA = null, slotB = null;
let totalReactions = REACTIONS.length;

// Build reaction lookup
let reactionMap = {};
REACTIONS.forEach(([a, b, r]) => {
    let k1 = a + "+" + b, k2 = b + "+" + a;
    reactionMap[k1] = r;
    reactionMap[k2] = r;
});

// ===== INIT =====
function init() {
    renderGrid();
    updateProgress();
    createBgParticles();
}

function renderGrid() {
    const grid = document.getElementById('elementGrid');
    grid.innerHTML = '';
    let elems = Array.from(discovered).sort((a,b) => {
        if (BASE_ELEMENTS.includes(a) && !BASE_ELEMENTS.includes(b)) return -1;
        if (!BASE_ELEMENTS.includes(a) && BASE_ELEMENTS.includes(b)) return 1;
        return a.localeCompare(b);
    });
    elems.forEach(name => {
        const orb = document.createElement('div');
        orb.className = 'element-orb';
        orb.draggable = true;
        orb.textContent = name;
        orb.id = 'elem-' + name.replace(/\s/g,'_');
        const c = ELEMENT_COLORS[name] || '#666';
        orb.style.background = `radial-gradient(circle at 35% 30%, ${c}, ${c}88)`;
        orb.style.boxShadow = `0 0 14px ${c}66, inset 0 0 12px ${c}44`;
        orb.style.animationDelay = (Math.random() * 3).toFixed(1) + 's';
        orb.addEventListener('dragstart', (e) => {
            e.dataTransfer.setData('text/plain', name);
            orb.classList.add('dragging');
            setTimeout(() => orb.classList.remove('dragging'), 200);
        });
        grid.appendChild(orb);
    });
}

// ===== DRAG & DROP =====
function onDragOver(e) {
    e.preventDefault();
    document.getElementById('cauldron').classList.add('drag-over');
}
function onDragLeave(e) {
    document.getElementById('cauldron').classList.remove('drag-over');
}
function onDrop(e) {
    e.preventDefault();
    document.getElementById('cauldron').classList.remove('drag-over');
    const name = e.dataTransfer.getData('text/plain');
    if (!name) return;
    if (!slotA) {
        slotA = name;
        document.getElementById('slot1').textContent = name;
        document.getElementById('slot1').classList.add('filled');
    } else if (!slotB) {
        slotB = name;
        document.getElementById('slot2').textContent = name;
        document.getElementById('slot2').classList.add('filled');
        attemptCombine();
    }
}

function clearCauldron() {
    slotA = null; slotB = null;
    document.getElementById('slot1').textContent = 'drop here';
    document.getElementById('slot1').classList.remove('filled');
    document.getElementById('slot2').textContent = 'drop here';
    document.getElementById('slot2').classList.remove('filled');
    document.getElementById('resultDisplay').innerHTML = '';
}

// ===== COMBINE =====
function attemptCombine() {
    const cauldron = document.getElementById('cauldron');
    cauldron.classList.add('active');
    setTimeout(() => cauldron.classList.remove('active'), 1800);
    spawnBubbles(8);

    const key = slotA + "+" + slotB;
    const result = reactionMap[key];

    if (result) {
        const isNew = !discovered.has(result);
        const reactionKey = [slotA, slotB].sort().join('+');
        const isNewReaction = !knownReactions.has(reactionKey);

        discovered.add(result);
        knownReactions.add(reactionKey);

        showResult(result, isNew);
        if (isNew) {
            renderGrid();
            spawnSparkles(result);
            showToast('🔮 Discovered: ' + result + '!');
        }
        updateProgress();
        addLog(slotA, slotB, result, isNewReaction);
        updateHints();
    } else {
        showFail();
    }
    setTimeout(clearCauldron, 2500);
}

function showResult(name, isNew) {
    const rd = document.getElementById('resultDisplay');
    const c = ELEMENT_COLORS[name] || '#666';
    rd.innerHTML = `<div class="result-orb" style="background:radial-gradient(circle at 35% 30%,${c},${c}88);box-shadow:0 0 20px ${c}66;">${name}</div>`;
    if (isNew) rd.innerHTML += '<span style="color:#ffd700;font-size:0.8rem;">✨ NEW!</span>';
}
function showFail() {
    document.getElementById('resultDisplay').innerHTML = '<span style="color:#ff6b35;">No reaction...</span>';
}

// ===== PROGRESS =====
function updateProgress() {
    const count = knownReactions.size;
    const pct = Math.round((count / totalReactions) * 100);
    document.getElementById('progressLabel').textContent = count + ' / ' + totalReactions + ' discovered (' + pct + '%)';
    document.getElementById('progressBar').style.width = pct + '%';
}

// ===== HINTS =====
function toggleHints() {
    const panel = document.getElementById('hintPanel');
    panel.classList.toggle('visible');
    updateHints();
}
function updateHints() {
    const list = document.getElementById('hintList');
    let html = '';
    let remaining = 0;
    REACTIONS.forEach(([a, b, r]) => {
        const key = [a, b].sort().join('+');
        if (!knownReactions.has(key) && discovered.has(a) && discovered.has(b)) {
            remaining++;
            html += `<div class="hint-item"><span class="q">?</span> + <span class="q">?</span> → ???</div>`;
        }
    });
    if (remaining === 0) {
        // Show hints for reactions where one element is undiscovered
        REACTIONS.forEach(([a, b, r]) => {
            const key = [a, b].sort().join('+');
            if (!knownReactions.has(key)) {
                const hasA = discovered.has(a);
                const hasB = discovered.has(b);
                if (hasA || hasB) {
                    remaining++;
                    const known = hasA ? a : b;
                    html += `<div class="hint-item">${known} + <span class="q">?</span> → ???</div>`;
                }
            }
        });
    }
    if (remaining === 0) html = '<div class="hint-item" style="color:#ffd700;">All reactions discovered! 🎉</div>';
    list.innerHTML = html;
}

// ===== DISCOVERY LOG =====
function addLog(a, b, r, isNew) {
    const log = document.getElementById('discoveryLog');
    const entry = document.createElement('div');
    entry.className = 'log-entry';
    entry.innerHTML = `${a} + ${b} → <strong style="color:${ELEMENT_COLORS[r]||'#ffd700'}">${r}</strong>${isNew ? ' ✨' : ''}`;
    log.appendChild(entry);
    log.scrollTop = log.scrollHeight;
}

// ===== TOAST =====
function showToast(msg) {
    const t = document.createElement('div');
    t.className = 'discovery-toast';
    t.textContent = msg;
    document.body.appendChild(t);
    setTimeout(() => t.remove(), 2500);
}

// ===== SPARKLES =====
function spawnSparkles(name) {
    const c = ELEMENT_COLORS[name] || '#ffd700';
    const cauldron = document.getElementById('cauldron');
    const rect = cauldron.getBoundingClientRect();
    const cx = rect.left + rect.width / 2;
    const cy = rect.top + rect.height / 2;
    for (let i = 0; i < 20; i++) {
        const s = document.createElement('div');
        s.className = 'sparkle';
        s.style.left = cx + 'px';
        s.style.top = cy + 'px';
        s.style.background = c;
        s.style.boxShadow = `0 0 6px ${c}`;
        const angle = (Math.PI * 2 * i) / 20;
        const dist = 60 + Math.random() * 80;
        s.style.setProperty('--dx', Math.cos(angle) * dist + 'px');
        s.style.setProperty('--dy', Math.sin(angle) * dist + 'px');
        document.body.appendChild(s);
        setTimeout(() => s.remove(), 900);
    }
}

// ===== BUBBLES =====
function spawnBubbles(count) {
    const cauldron = document.getElementById('cauldron');
    const rect = cauldron.getBoundingClientRect();
    for (let i = 0; i < count; i++) {
        const b = document.createElement('div');
        b.className = 'bubble';
        const size = 8 + Math.random() * 16;
        b.style.width = size + 'px';
        b.style.height = size + 'px';
        b.style.left = (rect.left + 20 + Math.random() * (rect.width - 40)) + 'px';
        b.style.top = (rect.top + rect.height * 0.4) + 'px';
        b.style.animationDelay = (Math.random() * 0.5) + 's';
        document.body.appendChild(b);
        setTimeout(() => b.remove(), 1500);
    }
}

// ===== BG PARTICLES =====
function createBgParticles() {
    const main = document.getElementById('mainArea');
    for (let i = 0; i < 25; i++) {
        const p = document.createElement('div');
        p.className = 'bg-particle';
        const size = 3 + Math.random() * 8;
        p.style.width = size + 'px';
        p.style.height = size + 'px';
        p.style.left = Math.random() * 100 + '%';
        p.style.top = Math.random() * 100 + '%';
        const colors = ['#ffd700', '#ff6b35', '#00bfff', '#228b22'];
        p.style.background = colors[Math.floor(Math.random() * colors.length)];
        p.style.animationDelay = (Math.random() * 6).toFixed(1) + 's';
        p.style.animationDuration = (4 + Math.random() * 4).toFixed(1) + 's';
        main.appendChild(p);
    }
}

// ===== KEYBOARD SHORTCUT =====
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') clearCauldron();
});

// ===== START =====
init();
</script>
</body>
</html>"""

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8102)
