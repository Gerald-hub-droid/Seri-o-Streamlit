
"""Flags of the World: an offline country and flag reference."""

import json
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from core.ui import setup_page


setup_page(
    "flags",
    "Flags of the World",
    "Explore the flags and countries of the world.",
    "🌍",
)


# ---------------------------------------------------------
# COUNTRY DATABASE
# UN member states plus the Holy See and Palestine.
# Format: country name, ISO alpha-2 code, continent.
# ---------------------------------------------------------

COUNTRIES = [
    ("Afghanistan", "AF", "Asia"),
    ("Albania", "AL", "Europe"),
    ("Algeria", "DZ", "Africa"),
    ("Andorra", "AD", "Europe"),
    ("Angola", "AO", "Africa"),
    ("Antigua and Barbuda", "AG", "North America"),
    ("Argentina", "AR", "South America"),
    ("Armenia", "AM", "Asia"),
    ("Australia", "AU", "Oceania"),
    ("Austria", "AT", "Europe"),
    ("Azerbaijan", "AZ", "Asia"),
    ("Bahamas", "BS", "North America"),
    ("Bahrain", "BH", "Asia"),
    ("Bangladesh", "BD", "Asia"),
    ("Barbados", "BB", "North America"),
    ("Belarus", "BY", "Europe"),
    ("Belgium", "BE", "Europe"),
    ("Belize", "BZ", "North America"),
    ("Benin", "BJ", "Africa"),
    ("Bhutan", "BT", "Asia"),
    ("Bolivia", "BO", "South America"),
    ("Bosnia and Herzegovina", "BA", "Europe"),
    ("Botswana", "BW", "Africa"),
    ("Brazil", "BR", "South America"),
    ("Brunei", "BN", "Asia"),
    ("Bulgaria", "BG", "Europe"),
    ("Burkina Faso", "BF", "Africa"),
    ("Burundi", "BI", "Africa"),
    ("Cabo Verde", "CV", "Africa"),
    ("Cambodia", "KH", "Asia"),
    ("Cameroon", "CM", "Africa"),
    ("Canada", "CA", "North America"),
    ("Central African Republic", "CF", "Africa"),
    ("Chad", "TD", "Africa"),
    ("Chile", "CL", "South America"),
    ("China", "CN", "Asia"),
    ("Colombia", "CO", "South America"),
    ("Comoros", "KM", "Africa"),
    ("Congo", "CG", "Africa"),
    ("Costa Rica", "CR", "North America"),
    ("Côte d'Ivoire", "CI", "Africa"),
    ("Croatia", "HR", "Europe"),
    ("Cuba", "CU", "North America"),
    ("Cyprus", "CY", "Europe"),
    ("Czechia", "CZ", "Europe"),
    ("Democratic Republic of the Congo", "CD", "Africa"),
    ("Denmark", "DK", "Europe"),
    ("Djibouti", "DJ", "Africa"),
    ("Dominica", "DM", "North America"),
    ("Dominican Republic", "DO", "North America"),
    ("Ecuador", "EC", "South America"),
    ("Egypt", "EG", "Africa"),
    ("El Salvador", "SV", "North America"),
    ("Equatorial Guinea", "GQ", "Africa"),
    ("Eritrea", "ER", "Africa"),
    ("Estonia", "EE", "Europe"),
    ("Eswatini", "SZ", "Africa"),
    ("Ethiopia", "ET", "Africa"),
    ("Fiji", "FJ", "Oceania"),
    ("Finland", "FI", "Europe"),
    ("France", "FR", "Europe"),
    ("Gabon", "GA", "Africa"),
    ("Gambia", "GM", "Africa"),
    ("Georgia", "GE", "Asia"),
    ("Germany", "DE", "Europe"),
    ("Ghana", "GH", "Africa"),
    ("Greece", "GR", "Europe"),
    ("Grenada", "GD", "North America"),
    ("Guatemala", "GT", "North America"),
    ("Guinea", "GN", "Africa"),
    ("Guinea-Bissau", "GW", "Africa"),
    ("Guyana", "GY", "South America"),
    ("Haiti", "HT", "North America"),
    ("Honduras", "HN", "North America"),
    ("Hungary", "HU", "Europe"),
    ("Iceland", "IS", "Europe"),
    ("India", "IN", "Asia"),
    ("Indonesia", "ID", "Asia"),
    ("Iran", "IR", "Asia"),
    ("Iraq", "IQ", "Asia"),
    ("Ireland", "IE", "Europe"),
    ("Israel", "IL", "Asia"),
    ("Italy", "IT", "Europe"),
    ("Jamaica", "JM", "North America"),
    ("Japan", "JP", "Asia"),
    ("Jordan", "JO", "Asia"),
    ("Kazakhstan", "KZ", "Asia"),
    ("Kenya", "KE", "Africa"),
    ("Kiribati", "KI", "Oceania"),
    ("Kuwait", "KW", "Asia"),
    ("Kyrgyzstan", "KG", "Asia"),
    ("Laos", "LA", "Asia"),
    ("Latvia", "LV", "Europe"),
    ("Lebanon", "LB", "Asia"),
    ("Lesotho", "LS", "Africa"),
    ("Liberia", "LR", "Africa"),
    ("Libya", "LY", "Africa"),
    ("Liechtenstein", "LI", "Europe"),
    ("Lithuania", "LT", "Europe"),
    ("Luxembourg", "LU", "Europe"),
    ("Madagascar", "MG", "Africa"),
    ("Malawi", "MW", "Africa"),
    ("Malaysia", "MY", "Asia"),
    ("Maldives", "MV", "Asia"),
    ("Mali", "ML", "Africa"),
    ("Malta", "MT", "Europe"),
    ("Marshall Islands", "MH", "Oceania"),
    ("Mauritania", "MR", "Africa"),
    ("Mauritius", "MU", "Africa"),
    ("Mexico", "MX", "North America"),
    ("Micronesia", "FM", "Oceania"),
    ("Moldova", "MD", "Europe"),
    ("Monaco", "MC", "Europe"),
    ("Mongolia", "MN", "Asia"),
    ("Montenegro", "ME", "Europe"),
    ("Morocco", "MA", "Africa"),
    ("Mozambique", "MZ", "Africa"),
    ("Myanmar", "MM", "Asia"),
    ("Namibia", "NA", "Africa"),
    ("Nauru", "NR", "Oceania"),
    ("Nepal", "NP", "Asia"),
    ("Netherlands", "NL", "Europe"),
    ("New Zealand", "NZ", "Oceania"),
    ("Nicaragua", "NI", "North America"),
    ("Niger", "NE", "Africa"),
    ("Nigeria", "NG", "Africa"),
    ("North Korea", "KP", "Asia"),
    ("North Macedonia", "MK", "Europe"),
    ("Norway", "NO", "Europe"),
    ("Oman", "OM", "Asia"),
    ("Pakistan", "PK", "Asia"),
    ("Palau", "PW", "Oceania"),
    ("Palestine", "PS", "Asia"),
    ("Panama", "PA", "North America"),
    ("Papua New Guinea", "PG", "Oceania"),
    ("Paraguay", "PY", "South America"),
    ("Peru", "PE", "South America"),
    ("Philippines", "PH", "Asia"),
    ("Poland", "PL", "Europe"),
    ("Portugal", "PT", "Europe"),
    ("Qatar", "QA", "Asia"),
    ("Romania", "RO", "Europe"),
    ("Russia", "RU", "Europe"),
    ("Rwanda", "RW", "Africa"),
    ("Saint Kitts and Nevis", "KN", "North America"),
    ("Saint Lucia", "LC", "North America"),
    ("Saint Vincent and the Grenadines", "VC", "North America"),
    ("Samoa", "WS", "Oceania"),
    ("San Marino", "SM", "Europe"),
    ("Sao Tome and Principe", "ST", "Africa"),
    ("Saudi Arabia", "SA", "Asia"),
    ("Senegal", "SN", "Africa"),
    ("Serbia", "RS", "Europe"),
    ("Seychelles", "SC", "Africa"),
    ("Sierra Leone", "SL", "Africa"),
    ("Singapore", "SG", "Asia"),
    ("Slovakia", "SK", "Europe"),
    ("Slovenia", "SI", "Europe"),
    ("Solomon Islands", "SB", "Oceania"),
    ("Somalia", "SO", "Africa"),
    ("South Africa", "ZA", "Africa"),
    ("South Korea", "KR", "Asia"),
    ("South Sudan", "SS", "Africa"),
    ("Spain", "ES", "Europe"),
    ("Sri Lanka", "LK", "Asia"),
    ("Sudan", "SD", "Africa"),
    ("Suriname", "SR", "South America"),
    ("Sweden", "SE", "Europe"),
    ("Switzerland", "CH", "Europe"),
    ("Syria", "SY", "Asia"),
    ("Tajikistan", "TJ", "Asia"),
    ("Tanzania", "TZ", "Africa"),
    ("Thailand", "TH", "Asia"),
    ("Timor-Leste", "TL", "Asia"),
    ("Togo", "TG", "Africa"),
    ("Tonga", "TO", "Oceania"),
    ("Trinidad and Tobago", "TT", "North America"),
    ("Tunisia", "TN", "Africa"),
    ("Türkiye", "TR", "Asia"),
    ("Turkmenistan", "TM", "Asia"),
    ("Tuvalu", "TV", "Oceania"),
    ("Uganda", "UG", "Africa"),
    ("Ukraine", "UA", "Europe"),
    ("United Arab Emirates", "AE", "Asia"),
    ("United Kingdom", "GB", "Europe"),
    ("United States", "US", "North America"),
    ("Uruguay", "UY", "South America"),
    ("Uzbekistan", "UZ", "Asia"),
    ("Vanuatu", "VU", "Oceania"),
    ("Vatican City", "VA", "Europe"),
    ("Venezuela", "VE", "South America"),
    ("Vietnam", "VN", "Asia"),
    ("Yemen", "YE", "Asia"),
    ("Zambia", "ZM", "Africa"),
    ("Zimbabwe", "ZW", "Africa"),
]


def get_flag(country_code):
    """Convert an ISO alpha-2 code into its regional-indicator flag."""
    return "".join(
        chr(ord(character) + 127397)
        for character in country_code.upper()
    )


MAP_PATH = Path(__file__).resolve().parent.parent / "assets" / "world_countries.geojson"
MAP_DATA_JSON = MAP_PATH.read_text(encoding="utf-8").strip().replace("</", "<\\/")
COUNTRY_DATA_JSON = json.dumps(
    COUNTRIES,
    ensure_ascii=False,
    separators=(",", ":"),
).replace("</", "<\\/")


MAP_COMPONENT = r"""
<div class="atlas">
  <div class="atlas-top">
    <div>
      <div class="atlas-eyebrow">INTERACTIVE ATLAS</div>
      <h2>Explore the world</h2>
      <p>Search for a country or select any shape on the map.</p>
    </div>
    <div class="atlas-counter"><strong id="visible-count">0</strong><span>places on map</span></div>
  </div>

  <div class="atlas-controls">
    <label class="search-box">
      <span aria-hidden="true">⌕</span>
      <input id="country-search" type="search" placeholder="Find a country..." autocomplete="off" aria-label="Search for a country">
    </label>
    <label class="region-box">
      <span>Region</span>
      <select id="region-filter" aria-label="Filter countries by region">
        <option value="all">All regions</option>
        <option>Africa</option>
        <option>Asia</option>
        <option>Europe</option>
        <option>North America</option>
        <option>South America</option>
        <option>Oceania</option>
        <option value="Other">Other places</option>
      </select>
    </label>
    <button id="reset-map" type="button">Reset map</button>
  </div>

  <div class="atlas-layout">
    <div class="map-card">
      <div class="map-canvas" id="map-canvas">
        <svg id="world-map" viewBox="0 0 1000 500" role="img" aria-label="Interactive world map"></svg>
        <div id="map-tooltip" class="map-tooltip" role="status"></div>
      </div>
      <div class="map-status"><span class="map-status-dot"></span><span id="map-status">Click a country to explore it.</span></div>
    </div>
    <aside class="place-card" id="place-card" aria-live="polite">
      <div class="place-card-kicker">SELECTED PLACE</div>
      <div class="place-flag" id="place-flag">🌐</div>
      <h3 id="place-name">Your next discovery</h3>
      <p id="place-hint">Tap a country on the map, or search its name to find it instantly.</p>
      <div class="place-rule"></div>
      <div class="place-meta"><span>Region</span><strong id="place-region">—</strong></div>
      <div class="place-meta"><span>ISO code</span><strong id="place-code">—</strong></div>
    </aside>
  </div>
  <div class="atlas-note">Generalized boundaries · Natural Earth 1:50m · Includes countries and territories</div>
</div>

<style>
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: transparent; font-family: Inter, system-ui, -apple-system, "Segoe UI", sans-serif; color: #e5edf7; }
.atlas { padding: 22px; border: 1px solid #263449; border-radius: 22px; background: linear-gradient(145deg, #101a2b, #0b1321 75%); box-shadow: 0 18px 44px rgba(2, 6, 23, .24); }
.atlas-top { display:flex; align-items:center; justify-content:space-between; gap:20px; margin-bottom:20px; }
.atlas-eyebrow { color:#8da8cc; font-size:.68rem; font-weight:800; letter-spacing:.18em; }
.atlas-top h2 { margin:5px 0 3px; color:#f8fafc; font-size:1.55rem; letter-spacing:-.035em; }
.atlas-top p { margin:0; color:#9eafc6; font-size:.88rem; }
.atlas-counter { display:flex; flex-direction:column; align-items:flex-end; }
.atlas-counter strong { color:#f8fafc; font-size:1.45rem; line-height:1.1; }
.atlas-counter span { color:#8da0ba; font-size:.68rem; letter-spacing:.08em; text-transform:uppercase; }
.atlas-controls { display:grid; grid-template-columns:minmax(180px,1fr) 220px auto; gap:10px; margin-bottom:14px; }
.search-box,.region-box { min-height:44px; display:flex; align-items:center; gap:10px; padding:0 13px; border:1px solid #2d3e56; border-radius:11px; background:#121e30; }
.search-box > span { color:#7dd3fc; font-size:1.35rem; line-height:1; }
.search-box input,.region-box select { width:100%; color:#f1f5f9; border:0; outline:0; background:transparent; font:inherit; }
.search-box input::placeholder { color:#71839d; }
.region-box > span { color:#8194ad; font-size:.72rem; white-space:nowrap; }
.region-box select { cursor:pointer; }
.region-box option { color:#e5edf7; background:#121e30; }
#reset-map { min-height:44px; padding:0 16px; border:1px solid #33445d; border-radius:11px; background:#19263a; color:#dbeafe; font-family:inherit; font-size:.8rem; font-weight:700; cursor:pointer; transition:background .2s,border-color .2s,transform .2s; }
#reset-map:hover { border-color:#7dd3fc; background:#20334b; transform:translateY(-1px); }
.atlas-layout { display:grid; grid-template-columns:minmax(0,1fr) 250px; gap:14px; align-items:stretch; }
.map-card,.place-card { border:1px solid #26364c; border-radius:16px; background:#0d1727; }
.map-card { min-width:0; padding:12px; }
.map-canvas { position:relative; width:100%; aspect-ratio:2/1; overflow:hidden; border-radius:11px; background:radial-gradient(ellipse at center, #18283a 0%, #101d2e 72%, #0d1727 100%); }
#world-map { display:block; width:100%; height:100%; }
.country { cursor:pointer; stroke:#26384a; stroke-width:.65; vector-effect:non-scaling-stroke; transition:fill .18s,stroke .18s,opacity .18s,filter .18s; }
.region-africa { fill:#77a99e; }
.region-asia { fill:#d2a86f; }
.region-europe { fill:#8797cc; }
.region-north-america { fill:#c47f7c; }
.region-south-america { fill:#ad8dc4; }
.region-oceania { fill:#83a96c; }
.region-other { fill:#8391a3; }
.country:hover,.country:focus-visible { fill:#fff3c4; stroke:#fff; stroke-width:1.6; filter:brightness(1.18); outline:none; }
.country.is-match { fill:#fb7185; stroke:#fff1f2; stroke-width:1.5; }
.country.is-selected { fill:#facc15; stroke:#fff; stroke-width:2; filter:drop-shadow(0 0 5px rgba(250,204,21,.8)); }
.country.is-hidden { display:none; }
.map-tooltip { position:absolute; z-index:4; display:none; max-width:210px; padding:7px 10px; border:1px solid #3a4b62; border-radius:8px; background:#0b1220; color:#f8fafc; font-size:.75rem; font-weight:700; pointer-events:none; box-shadow:0 8px 20px rgba(0,0,0,.32); }
.map-status { display:flex; align-items:center; gap:8px; min-height:27px; padding:7px 2px 0; color:#92a5be; font-size:.72rem; }
.map-status-dot { width:7px; height:7px; flex:0 0 auto; border-radius:50%; background:#38bdf8; box-shadow:0 0 8px #38bdf8; }
.place-card { min-height:100%; padding:18px; display:flex; flex-direction:column; align-items:flex-start; background:linear-gradient(150deg,#15243a,#0e1929); }
.place-card-kicker { color:#91a9c9; font-size:.64rem; font-weight:800; letter-spacing:.16em; }
.place-flag { min-height:72px; margin-top:8px; font-size:3.25rem; line-height:1.35; }
.place-card h3 { margin:5px 0 6px; color:#f8fafc; font-size:1.18rem; letter-spacing:-.02em; }
.place-card p { min-height:44px; margin:0; color:#9eafc6; font-size:.78rem; line-height:1.55; }
.place-rule { width:100%; height:1px; margin:15px 0 10px; background:#2a3a50; }
.place-meta { width:100%; display:flex; justify-content:space-between; gap:10px; padding:8px 0; border-bottom:1px solid rgba(42,58,80,.7); font-size:.72rem; }
.place-meta span { color:#8194ad; }
.place-meta strong { color:#e2e8f0; text-align:right; }
.atlas-note { margin-top:12px; color:#71839c; font-size:.65rem; }
@media(max-width:780px) {
  .atlas { padding:15px; }
  .atlas-layout { grid-template-columns:1fr; }
  .place-card { min-height:unset; display:grid; grid-template-columns:64px minmax(0,1fr); column-gap:12px; }
  .place-card-kicker,.place-rule,.place-meta { grid-column:1/-1; }
  .place-flag { grid-row:2/4; min-height:52px; margin:0; font-size:2.6rem; }
  .place-card h3 { align-self:end; margin:0; }
  .place-card p { grid-column:2; min-height:0; }
  .place-rule { margin:10px 0 4px; }
}
@media(max-width:560px) {
  .atlas-top { align-items:flex-start; }
  .atlas-top h2 { font-size:1.3rem; }
  .atlas-counter { padding-top:6px; }
  .atlas-counter strong { font-size:1.15rem; }
  .atlas-counter span { font-size:.56rem; }
  .atlas-controls { grid-template-columns:1fr 1fr; }
  .search-box { grid-column:1/-1; }
  #reset-map { min-height:40px; }
  .map-card { padding:7px; }
  .place-card { padding:14px; }
}
@media(prefers-reduced-motion:reduce) {
  *,*::before,*::after { scroll-behavior:auto !important; transition:none !important; }
}
</style>

<script>
const MAP_DATA = __MAP_DATA__;
const COUNTRY_ROWS = __COUNTRY_ROWS__;
const svgNS = "http://www.w3.org/2000/svg";
const map = document.getElementById("world-map");
const canvas = document.getElementById("map-canvas");
const searchInput = document.getElementById("country-search");
const regionSelect = document.getElementById("region-filter");
const tooltip = document.getElementById("map-tooltip");
const countryPaths = [];

function normalize(value) {
  return String(value || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().trim();
}

const countriesByName = new Map(COUNTRY_ROWS.map(([name, code, continent]) => [normalize(name), {name, code, continent}]));
const countriesByCode = new Map(COUNTRY_ROWS.map(([name, code, continent]) => [code, {name, code, continent}]));
const codeCounts = {};
MAP_DATA.features.forEach((feature) => {
  const code = feature.properties.code;
  if (code) codeCounts[code] = (codeCounts[code] || 0) + 1;
});

function placeInfo(feature) {
  const properties = feature.properties;
  const code = properties.code || "";
  const namedCountry = countriesByName.get(normalize(properties.name));
  const codedCountry = countriesByCode.get(code);
  const name = namedCountry?.name || (codeCounts[code] === 1 && codedCountry ? codedCountry.name : properties.name);
  return {
    name,
    rawName: properties.name,
    code,
    continent: properties.continent || "Other",
    region: ["Seven seas (open ocean)", "Antarctica"].includes(properties.continent) ? "Other" : properties.continent || "Other",
  };
}

function getFlag(code) {
  if (!/^[A-Z]{2}$/.test(code)) return "🌐";
  return String.fromCodePoint(...[...code].map(character => character.codePointAt(0) + 127397));
}

function project([longitude, latitude]) {
  return [(longitude + 180) / 360 * 1000, (90 - latitude) / 180 * 500];
}

function ringPath(ring) {
  const segments = [];
  let segment = [];
  let previous = null;
  for (const point of ring) {
    const [longitude, latitude] = point;
    if (previous && Math.abs(longitude - previous[0]) > 180) {
      const direction = previous[0] > 0 ? 1 : -1;
      const edge = direction * 180;
      const adjustedLongitude = longitude + direction * 360;
      const fraction = (edge - previous[0]) / (adjustedLongitude - previous[0]);
      const edgeLatitude = previous[1] + fraction * (latitude - previous[1]);
      segment.push([edge, edgeLatitude]);
      if (segment.length > 1) segments.push(segment);
      segment = [[-edge, edgeLatitude], [longitude, latitude]];
    } else {
      segment.push([longitude, latitude]);
    }
    previous = [longitude, latitude];
  }
  if (segment.length > 1) segments.push(segment);
  return segments.map(points => points.map((point, index) => {
    const [x, y] = project(point);
    return `${index === 0 ? "M" : "L"}${x.toFixed(2)},${y.toFixed(2)}`;
  }).join(" ") + " Z").join(" ");
}

function geometryPath(geometry) {
  const polygons = geometry.type === "Polygon" ? [geometry.coordinates] : geometry.coordinates;
  return polygons.map(polygon => polygon.map(ringPath).join(" ")).join(" ");
}

function ringArea(ring) {
  let area = 0;
  for (let index = 0; index < ring.length - 1; index++) {
    area += ring[index][0] * ring[index + 1][1] - ring[index + 1][0] * ring[index][1];
  }
  return Math.abs(area / 2);
}

function featureArea(feature) {
  const polygons = feature.geometry.type === "Polygon"
    ? [feature.geometry.coordinates]
    : feature.geometry.coordinates;
  return polygons.reduce((total, polygon) => total + polygon.reduce(
    (area, ring, index) => area + (index === 0 ? 1 : -1) * ringArea(ring),
    0,
  ), 0);
}

function setText(id, text) {
  document.getElementById(id).textContent = text;
}

function showPlace(feature) {
  const name = document.getElementById("place-name");
  const hint = document.getElementById("place-hint");
  const flag = document.getElementById("place-flag");
  const region = document.getElementById("place-region");
  const code = document.getElementById("place-code");
  if (!feature) {
    flag.textContent = "🌐";
    name.textContent = searchInput.value.trim() ? "No matching place" : "Your next discovery";
    hint.textContent = searchInput.value.trim()
      ? "Try another country name, spelling, or ISO code."
      : "Tap a country on the map, or search its name to find it instantly.";
    region.textContent = "—";
    code.textContent = "—";
    return;
  }
  const place = placeInfo(feature);
  flag.textContent = getFlag(place.code);
  name.textContent = place.name;
  hint.textContent = place.rawName !== place.name ? `Mapped as ${place.rawName}.` : "Selected on the world map.";
  region.textContent = place.region;
  code.textContent = place.code || "Not assigned";
}

function featureMatches(feature, query) {
  if (!query) return false;
  const place = placeInfo(feature);
  return normalize(place.name).includes(query)
    || normalize(place.rawName).includes(query)
    || (query.length === 2 && normalize(place.code) === query);
}

[...MAP_DATA.features]
  .sort((left, right) => featureArea(right) - featureArea(left))
  .forEach((feature, index) => {
  const path = document.createElementNS(svgNS, "path");
  const place = placeInfo(feature);
  const regionClass = normalize(place.region).replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || "other";
  path.setAttribute("d", geometryPath(feature.geometry));
  path.setAttribute("class", `country region-${regionClass}`);
  path.setAttribute("fill-rule", "evenodd");
  path.setAttribute("tabindex", "0");
  path.setAttribute("role", "button");
  path.setAttribute("aria-label", `Select ${place.name}`);
  path.dataset.index = String(index);
  path.addEventListener("click", () => {
    selectedFeature = feature;
    paintMap();
    });
  path.addEventListener("keydown", (event) => {
    if (event.key === "Enter" || event.key === " ") {
      event.preventDefault();
      selectedFeature = feature;
      paintMap();
    }
  });
  path.addEventListener("pointerenter", () => {
    const current = placeInfo(feature);
    tooltip.textContent = current.code ? `${current.name} · ${current.code}` : current.name;
    tooltip.style.display = "block";
  });
  path.addEventListener("pointermove", (event) => {
    const bounds = canvas.getBoundingClientRect();
    tooltip.style.left = `${Math.min(bounds.width - 210, Math.max(8, event.clientX - bounds.left + 12))}px`;
    tooltip.style.top = `${Math.min(bounds.height - 38, Math.max(8, event.clientY - bounds.top + 12))}px`;
  });
  path.addEventListener("pointerleave", () => { tooltip.style.display = "none"; });
  map.appendChild(path);
  countryPaths.push({feature, path, place});
});

let selectedFeature = null;

function paintMap() {
  const query = normalize(searchInput.value);
  const region = regionSelect.value;
  let visibleCount = 0;
  let matchCount = 0;
  for (const item of countryPaths) {
    const visible = region === "all" || item.place.region === region;
    const matched = visible && featureMatches(item.feature, query);
    item.path.classList.toggle("is-hidden", !visible);
    item.path.classList.toggle("is-match", matched);
    item.path.classList.toggle("is-selected", item.feature === selectedFeature);
    item.path.setAttribute("aria-pressed", item.feature === selectedFeature ? "true" : "false");
    if (visible) visibleCount++;
    if (matched) matchCount++;
  }
  setText("visible-count", String(visibleCount));
  if (query) {
    setText("map-status", matchCount ? `${matchCount} ${matchCount === 1 ? "match" : "matches"} highlighted · select a shape for details.` : "No matching places. Try another search.");
  } else {
    setText("map-status", selectedFeature ? "Selected place highlighted on the map." : "Click a country to explore it.");
  }
  showPlace(selectedFeature);
}

searchInput.addEventListener("input", () => {
  const query = normalize(searchInput.value);
  const visibleMatches = countryPaths.filter(item =>
    (regionSelect.value === "all" || item.place.region === regionSelect.value)
    && featureMatches(item.feature, query)
  );
  const exact = visibleMatches.find(item => normalize(item.place.name) === query);
  selectedFeature = query ? (exact || visibleMatches[0] || {}).feature || null : null;
  paintMap();
});

regionSelect.addEventListener("change", () => {
  const query = normalize(searchInput.value);
  const visibleMatches = countryPaths.filter(item =>
    (regionSelect.value === "all" || item.place.region === regionSelect.value)
    && featureMatches(item.feature, query)
  );
  if (query) {
    const exact = visibleMatches.find(item => normalize(item.place.name) === query);
    selectedFeature = (exact || visibleMatches[0] || {}).feature || null;
  } else if (selectedFeature && !visibleMatches.some(item => item.feature === selectedFeature)) {
    selectedFeature = null;
  }
  paintMap();
});

document.getElementById("reset-map").addEventListener("click", () => {
  searchInput.value = "";
  regionSelect.value = "all";
  selectedFeature = null;
  paintMap();
  searchInput.focus();
});

paintMap();
</script>
"""


def render_map():
    map_html = (
        MAP_COMPONENT
        .replace("__MAP_DATA__", MAP_DATA_JSON)
        .replace("__COUNTRY_ROWS__", COUNTRY_DATA_JSON)
    )
    components.html(
        map_html,
        height=690,
        scrolling=False,
    )


render_map()

with st.expander("Browse the country directory"):
    st.dataframe(
        [
            {
                "Flag": get_flag(code),
                "Country": name,
                "Region": continent,
                "ISO code": code,
            }
            for name, code, continent in COUNTRIES
        ],
        use_container_width=True,
        hide_index=True,
        height=420,
    )

st.caption(
    "Map boundaries are generalized Natural Earth data (1:50m). "
    "The map includes countries and territories; small islands may be simplified."
)
