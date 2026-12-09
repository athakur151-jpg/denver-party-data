"use strict";

// ---- Settings ----
const BAR_NIGHTS_URL = "https://raw.githubusercontent.com/athakur151-jpg/denver-party-data/main/bar_nights.json";
// SeatGeek "Client ID" (public identifier, not a secret key). Anyone who views this page's code can see it.
const SEATGEEK_CLIENT_ID = "MTUxMDI0MzB8MTc5Njc5OTcwNi4wNzY1NDYy";
const TZ = "America/Denver";

const CATEGORIES = {
  LIVE_MUSIC: { label: "Live music", color: "#7C4DFF" },
  FESTIVAL: { label: "Festivals", color: "#FF6D00" },
  KARAOKE: { label: "Karaoke", color: "#E91E63" },
  TRIVIA: { label: "Trivia", color: "#00897B" },
  THEME_NIGHT: { label: "Bar theme nights", color: "#1E88E5" },
};
const RANGES = {
  TONIGHT: "Tonight",
  THIS_WEEKEND: "This weekend",
  NEXT_7_DAYS: "Next 7 days",
  NEXT_30_DAYS: "Next 30 days",
};
const DAY_NAMES = ["SUNDAY", "MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY"];

// ---- Dates as "YYYY-MM-DD" strings, always in Denver time ----
function todayDenver() {
  return new Intl.DateTimeFormat("en-CA", { timeZone: TZ, year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date());
}
function toUTC(d) { const [y, m, dd] = d.split("-").map(Number); return new Date(Date.UTC(y, m - 1, dd)); }
function addDays(d, n) { const t = toUTC(d); t.setUTCDate(t.getUTCDate() + n); return t.toISOString().slice(0, 10); }
function dow(d) { return toUTC(d).getUTCDay(); } // 0 = Sunday
function dayOfMonth(d) { return Number(d.slice(8, 10)); }

function rangeWindow(range, today) {
  switch (range) {
    case "TONIGHT": return [today, today];
    case "THIS_WEEKEND": {
      const w = dow(today);
      const start = (w === 6 || w === 0) ? today : addDays(today, 5 - w);
      const end = w === 0 ? today : addDays(today, 7 - w);
      return [start, end];
    }
    case "NEXT_7_DAYS": return [today, addDays(today, 6)];
    default: return [today, addDays(today, 29)];
  }
}

function fmtDay(d, today) {
  if (d === today) return "Tonight";
  if (d === addDays(today, 1)) return "Tomorrow";
  return toUTC(d).toLocaleDateString("en-US", { weekday: "short", month: "short", day: "numeric", timeZone: "UTC" });
}
function fmtTime(t) {
  if (!t) return "";
  let [h, m] = t.split(":").map(Number);
  const ampm = h >= 12 ? "PM" : "AM";
  h = h % 12 || 12;
  return `${h}:${String(m).padStart(2, "0")} ${ampm}`;
}
function whenText(e, today) {
  const day = fmtDay(e.date, today);
  return e.startTime ? `${day} · ${fmtTime(e.startTime)}` : day;
}

// ---- Data: curated bar nights (trivia, karaoke, theme nights, free live music) ----
function isValidBarNights(json) {
  return json && Array.isArray(json.barNights) && json.barNights.length >= 20;
}
async function loadBarNightsJson() {
  try {
    const res = await fetch(BAR_NIGHTS_URL, { cache: "no-cache" });
    if (!res.ok) throw new Error("HTTP " + res.status);
    const json = await res.json();
    if (!isValidBarNights(json)) throw new Error("bad data");
    localStorage.setItem("barNights", JSON.stringify(json));
    return json;
  } catch (err) {
    const cached = localStorage.getItem("barNights");
    if (cached) return JSON.parse(cached);
    throw err;
  }
}
function expandBarNights(json, from, to) {
  const out = [];
  for (const n of json.barNights) {
    const base = {
      title: n.title, category: n.category, startTime: n.startTime || null,
      venue: n.venue, address: n.address || null, city: n.city || "Denver",
      description: n.description || null, price: n.price || null, url: n.url || null,
      image: null, source: "Curated Denver bar nights", verified: n.verified !== false,
    };
    if (!CATEGORIES[n.category]) continue;
    let dates = [];
    if (n.date) {
      if (n.date >= from && n.date <= to) dates = [n.date];
    } else {
      const days = new Set((n.days || []).map((s) => s.toUpperCase()));
      const weeks = new Set(n.weeksOfMonth || []);
      for (let d = from; d <= to; d = addDays(d, 1)) {
        if (!days.has(DAY_NAMES[dow(d)])) continue;
        if (weeks.size && !weeks.has(Math.floor((dayOfMonth(d) - 1) / 7) + 1)) continue;
        if (n.startsOn && d < n.startsOn) continue;
        if (n.endsOn && d > n.endsOn) continue;
        dates.push(d);
      }
    }
    for (const d of dates) out.push({ ...base, id: `${n.id}@${d}`, date: d });
  }
  return out;
}

// ---- Data: concerts & music festivals from SeatGeek ----
async function seatGeekPages(taxonomy, from, to) {
  const all = [];
  for (let page = 1; page <= 5; page++) {
    const p = new URLSearchParams({
      client_id: SEATGEEK_CLIENT_ID, "venue.city": "Denver", "venue.state": "CO", "taxonomies.name": taxonomy,
      "datetime_local.gte": from + "T00:00:00", "datetime_local.lt": addDays(to, 1) + "T00:00:00",
      sort: "datetime_local.asc", per_page: "100", page: String(page),
    });
    const res = await fetch("https://api.seatgeek.com/2/events?" + p);
    if (!res.ok) throw new Error("SeatGeek HTTP " + res.status);
    const batch = (await res.json()).events || [];
    all.push(...batch);
    if (batch.length < 100) break;
  }
  return all;
}
function money(n) { return "$" + Math.round(n); }
function parseSeatGeek(e) {
  if (!e.datetime_local) return null;
  const v = e.venue || {};
  if ((v.city || "").toLowerCase() !== "denver") return null;
  const title = e.title || "";
  const isFest = (e.type || "").toLowerCase().includes("festival") || title.toLowerCase().includes("fest");
  const s = e.stats || {};
  const lo = s.lowest_price, hi = s.highest_price;
  const price = lo == null ? null : (hi == null || hi === lo ? money(lo) : `${money(lo)} – ${money(hi)}`);
  const perf = (e.performers || [])[0] || {};
  return {
    id: "sg:" + e.id, title, category: isFest ? "FESTIVAL" : "LIVE_MUSIC",
    date: e.datetime_local.slice(0, 10),
    startTime: e.time_tbd ? null : e.datetime_local.slice(11, 16),
    venue: (v.name || "Venue TBA").replace(/ - Denver$/, "").replace(/ - CO$/, ""),
    address: v.address || null, city: v.city || "Denver",
    description: perf.name && perf.name !== title ? "Featuring " + perf.name : null,
    price, image: perf.image || null, url: e.url || null, source: "SeatGeek", verified: true,
  };
}
async function loadSeatGeek(from, to) {
  try {
    const raw = [...await seatGeekPages("concert", from, to), ...await seatGeekPages("music_festival", from, to)];
    const events = raw.map(parseSeatGeek).filter(Boolean);
    localStorage.setItem("seatgeek", JSON.stringify(events));
    return events;
  } catch (err) {
    const cached = localStorage.getItem("seatgeek");
    if (cached) return JSON.parse(cached).filter((e) => e.date >= from);
    throw err;
  }
}

// ---- State ----
const state = {
  all: [],
  failed: [],
  loading: true,
  range: localStorage.getItem("range") || "TONIGHT",
  categories: new Set(JSON.parse(localStorage.getItem("categories") || "[]")),
};

async function loadAll() {
  state.loading = true; render();
  const today = todayDenver();
  const from = today, to = addDays(today, 29);
  const [bars, sg] = await Promise.allSettled([
    loadBarNightsJson().then((j) => expandBarNights(j, from, to)),
    loadSeatGeek(from, to),
  ]);
  state.failed = [];
  const events = [];
  if (bars.status === "fulfilled") events.push(...bars.value); else state.failed.push("bar nights list");
  if (sg.status === "fulfilled") events.push(...sg.value); else state.failed.push("concerts (SeatGeek)");
  const seen = new Set();
  state.all = events.filter((e) => !seen.has(e.id) && seen.add(e.id))
    .sort((a, b) => a.date.localeCompare(b.date) || (a.startTime || "99").localeCompare(b.startTime || "99") || a.title.localeCompare(b.title));
  state.loading = false;
  render();
  hideSplash();
}

function visibleEvents() {
  const today = todayDenver();
  const [from, to] = rangeWindow(state.range, today);
  return state.all.filter((e) => e.date >= from && e.date <= to &&
    (state.categories.size === 0 || state.categories.has(e.category)));
}

// ---- Rendering ----
const $ = (id) => document.getElementById(id);
function esc(s) { return String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c])); }
function tag(cat) { const c = CATEGORIES[cat]; return `<span class="tag" style="background:${c.color}">${esc(c.label)}</span>`; }
function chip(label, pressed, data) { return `<button class="chip" aria-pressed="${pressed}" ${data}>${esc(label)}</button>`; }
function safeUrl(u) { return /^https?:\/\//i.test(u || "") ? u : null; }

function render() {
  $("range-chips").innerHTML = Object.entries(RANGES).map(([k, l]) => chip(l, state.range === k, `data-range="${k}"`)).join("");
  $("cat-chips").innerHTML = chip("All", state.categories.size === 0, `data-cat="ALL"`) +
    Object.entries(CATEGORIES).map(([k, c]) => chip(c.label, state.categories.has(k), `data-cat="${k}"`)).join("");
  $("notices").innerHTML = state.failed.length
    ? `<div class="notice">Couldn't reach: ${esc(state.failed.join(", "))}. Showing what loaded. Pull refresh (↻) to try again.</div>` : "";

  const list = $("events");
  if (state.loading && state.all.length === 0) { $("count").textContent = ""; list.innerHTML = `<div class="spinner"></div>`; return; }
  const today = todayDenver();
  const ev = visibleEvents();
  $("count").textContent = ev.length ? `${ev.length} party night${ev.length === 1 ? "" : "s"}` : "";
  if (!ev.length) { list.innerHTML = `<li class="empty">No party nights match these filters. Try a wider date range.</li>`; return; }
  let html = "", lastDay = null;
  const multiDay = state.range !== "TONIGHT";
  for (const e of ev) {
    if (multiDay && e.date !== lastDay) { html += `<li class="day-head">${esc(fmtDay(e.date, today))}</li>`; lastDay = e.date; }
    html += `<li class="card" data-id="${esc(e.id)}">
      ${tag(e.category)}
      <h2>${esc(e.title)}</h2>
      <div class="when">${esc(whenText(e, today))}</div>
      <div class="small">${esc(e.venue)} · ${esc(e.city)}</div>
      ${e.price ? `<div class="small">${esc(e.price)}</div>` : ""}
    </li>`;
  }
  list.innerHTML = html;
}

function renderDetail(id) {
  const e = state.all.find((x) => x.id === id);
  const today = todayDenver();
  if (!e) { $("detail").innerHTML = `<p>Event not found.</p>`; return; }
  const q = encodeURIComponent(`${e.venue}, ${e.address || ""} ${e.city}, CO`);
  const url = safeUrl(e.url);
  $("detail").innerHTML = `
    ${safeUrl(e.image) ? `<img class="hero" src="${esc(e.image)}" alt="">` : ""}
    <div>${tag(e.category)}</div>
    <h2>${esc(e.title)}</h2>
    <div class="when" style="font-size:17px">${esc(whenText(e, today))}</div>
    <div><b>${esc(e.venue)}</b><div class="small">${esc([e.address, e.city].filter(Boolean).join(", "))}</div></div>
    ${e.price ? `<div>Price: ${esc(e.price)}</div>` : ""}
    ${e.description ? `<div>${esc(e.description)}</div>` : ""}
    <div class="small">Source: ${esc(e.source)}</div>
    <div class="buttons">
      <a class="btn outline" href="https://maps.apple.com/?q=${q}" target="_blank" rel="noopener">Directions</a>
      ${url ? `<a class="btn primary" href="${esc(url)}" target="_blank" rel="noopener">Tickets / info</a>` : ""}
    </div>`;
}

// ---- Navigation: list <-> detail using the URL hash, so the back gesture works ----
function route() {
  const m = location.hash.match(/^#e=(.+)$/);
  if (m) {
    renderDetail(decodeURIComponent(m[1]));
    $("list-view").hidden = true; $("detail-view").hidden = false; window.scrollTo(0, 0);
  } else {
    $("detail-view").hidden = true; $("list-view").hidden = false;
    if (state.listScroll != null) window.scrollTo(0, state.listScroll);
  }
}

function hideSplash() {
  const s = $("splash");
  if (s && !s.classList.contains("hide")) { s.classList.add("hide"); setTimeout(() => s.remove(), 400); }
}

// ---- Events ----
document.addEventListener("click", (ev) => {
  const t = ev.target.closest("[data-range],[data-cat],.card");
  if (!t) return;
  if (t.dataset.range) { state.range = t.dataset.range; localStorage.setItem("range", state.range); render(); }
  else if (t.dataset.cat) {
    const c = t.dataset.cat;
    if (c === "ALL") state.categories.clear();
    else if (state.categories.has(c)) state.categories.delete(c); else state.categories.add(c);
    localStorage.setItem("categories", JSON.stringify([...state.categories]));
    render();
  } else if (t.classList.contains("card")) {
    state.listScroll = window.scrollY;
    location.hash = "e=" + encodeURIComponent(t.dataset.id);
  }
});
$("back").addEventListener("click", () => { if (location.hash) history.back(); });
$("refresh").addEventListener("click", loadAll);
window.addEventListener("hashchange", route);
// Reload listings when the app comes back to the screen on a new day.
let loadedOn = todayDenver();
document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "visible" && todayDenver() !== loadedOn) { loadedOn = todayDenver(); loadAll(); }
});

// "Add to Home Screen" tip for iPhone Safari visitors who haven't installed it yet.
const isIOS = /iPhone|iPad|iPod/.test(navigator.userAgent);
const standalone = window.navigator.standalone === true || matchMedia("(display-mode: standalone)").matches;
if (isIOS && !standalone && !localStorage.getItem("tipDismissed")) $("install-tip").hidden = false;
$("dismiss-tip").addEventListener("click", () => { localStorage.setItem("tipDismissed", "1"); $("install-tip").hidden = true; });

setTimeout(hideSplash, 2500); // never leave the splash up for long, even on a slow network
if (location.hash) history.replaceState(null, "", location.pathname); // always open on the list
route();
loadAll();
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => {});
