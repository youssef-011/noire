import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const source = resolve(root, 'data/catalogue/signature-collection.json');
const outDir = resolve(root, 'assets/brand/products/signature-collection');
const detailDir = resolve(outDir, 'details');
const data = JSON.parse(readFileSync(source, 'utf8'));
const fail = (message) => { throw new Error(message); };
const unique = (values) => new Set(values).size === values.length;
const collectionIds = new Set(data.collections.map((x) => x.id));
const ids = data.products.map((x) => x.id), slugs = data.products.map((x) => x.slug);
if (data.products.length !== 12 || !unique(ids) || !unique(slugs)) fail('Expected twelve products with unique IDs and slugs.');
if (data.collections.length !== 3 || !unique(data.collections.map((x) => x.id))) fail('Expected three distinct collections.');
for (const group of data.collections) if (data.products.filter((p) => p.collectionId === group.id).length !== 4) fail(`${group.id}: expected four fragrances.`);
for (const p of data.products) {
  const t = data.treatments[p.treatmentId];
  if (!collectionIds.has(p.collectionId) || !t) fail(`${p.id}: invalid collection or treatment reference.`);
  if (!/^#[0-9a-f]{6}$/i.test(t.hex) || !/^#[0-9a-f]{6}$/i.test(t.glass.tintHex) || !/^#[0-9a-f]{6}$/i.test(t.liquid.hex)) fail(`${p.id}: invalid color token.`);
  if (!['clear', 'smoked'].includes(t.glass.mode) || t.glass.tintOpacity < 0 || t.glass.tintOpacity > .3 || t.liquid.level < .8 || t.liquid.level > .95) fail(`${p.id}: invalid concept rendering values.`);
  const noteIds = p.signatureNotes.map((n) => n.id);
  if (noteIds.length !== 3 || !unique(noteIds)) fail(`${p.id}: expected three distinct notes.`);
  const refs = [...p.scentPyramid.top, ...p.scentPyramid.heart, ...p.scentPyramid.base];
  if (refs.length !== 3 || !unique(refs) || refs.some((id) => !noteIds.includes(id))) fail(`${p.id}: pyramid must reference each canonical note exactly once.`);
}
const esc = (value) => String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;').replaceAll("'", '&apos;');
const rgb = (hex) => hex.match(/[0-9a-f]{2}/ig).map((v) => parseInt(v, 16));
const shade = (hex, amount) => '#' + rgb(hex).map((v) => Math.max(0, Math.min(255, Math.round(v * amount))).toString(16).padStart(2, '0')).join('');
const fontCss = (prefix) => `
  @font-face { font-family: 'NOIRE Display'; src: url('${prefix}CormorantGaramond%5Bwght%5D.ttf') format('truetype'); font-style: normal; font-weight: 300 700; }
  @font-face { font-family: 'NOIRE Text'; src: url('${prefix}Manrope%5Bwght%5D.ttf') format('truetype'); font-style: normal; font-weight: 200 800; }
  .brand { font: 400 25px 'NOIRE Display', Georgia, serif; letter-spacing: 4.2px; }
  .house { font: 500 8px 'NOIRE Text', Arial, sans-serif; letter-spacing: 2.45px; }
  .name { font: 400 22px 'NOIRE Display', Georgia, serif; letter-spacing: 1.15px; }
  .line { font: italic 400 10px 'NOIRE Display', Georgia, serif; }
`;
const labelMarkup = (p, t, prefix) => `
  <g id="ivory-label-${p.slug}">
    <rect x="97" y="264" width="206" height="140" rx="1" fill="url(#${prefix}-paper)" stroke="#C8C0B2" stroke-width="1.3"/>
    <path d="M99 266v136" stroke="#FFFFFF" stroke-opacity=".62" stroke-width="1"/>
    <rect x="97" y="264" width="4" height="140" fill="${t.hex}"/>
    <text class="brand" x="200" y="294" text-anchor="middle" fill="#10191C">NOIRÉ</text>
    <text class="house" x="200" y="312" text-anchor="middle" fill="#24231F">MAISON DE PARFUM</text>
    <path d="M153 324h94" stroke="${t.hex}" stroke-width="1"/>
    <text class="name" x="200" y="356" text-anchor="middle" fill="#10191C">${esc(p.name)}</text>
    <text class="line" x="200" y="381" text-anchor="middle" fill="#34342F">${esc(p.tagline)}</text>
  </g>`;
const bottleSvg = (p, viewBox = '0 0 400 620', detail = false) => {
  const t = data.treatments[p.treatmentId], prefix = `r-${p.slug}`;
  const liquidTop = Math.round(493 - t.liquid.level * 300);
  const title = detail ? `${p.name} — enlarged ivory label detail` : `${p.name} — dimensional fictional bottle concept`;
  const desc = detail ? `Enlarged label and glass-edge detail for the fictional ${p.name} bottle concept. The label remains editable text.` : `Dimensional 2.5D SVG concept for fictional fragrance ${p.name}: beveled ${t.glass.mode} glass, visible edge thickness, ${t.liquid.tone} concept liquid at an illustrative near-full level, soft studio reflections, and a matte black cylindrical cap. No volume or physical accuracy is implied.`;
  return `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="${viewBox}" role="img" aria-labelledby="title desc">
  <title id="title">${esc(title)}</title><desc id="desc">${esc(desc)}</desc>
  <style>${fontCss(detail ? '../../../fonts/' : '../../fonts/')}</style>
  <defs>
    <linearGradient id="${prefix}-glass" x1="0" y1="0" x2="1" y2=".15"><stop offset="0" stop-color="#E4E7E2" stop-opacity=".36"/><stop offset=".16" stop-color="${t.glass.tintHex}" stop-opacity="${t.glass.tintOpacity}"/><stop offset=".48" stop-color="#FFFFFF" stop-opacity=".08"/><stop offset=".86" stop-color="${t.glass.tintHex}" stop-opacity="${Math.min(.3, t.glass.tintOpacity + .05)}"/><stop offset="1" stop-color="#E4E7E2" stop-opacity=".36"/></linearGradient>
    <linearGradient id="${prefix}-edge" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E4E7E2" stop-opacity=".52"/><stop offset=".32" stop-color="#FFFFFF" stop-opacity=".07"/><stop offset=".7" stop-color="${t.glass.tintHex}" stop-opacity=".18"/><stop offset="1" stop-color="#E4E7E2" stop-opacity=".45"/></linearGradient>
    <linearGradient id="${prefix}-liquid" x1="0" y1="0" x2=".2" y2="1"><stop offset="0" stop-color="${shade(t.liquid.hex, 1.18)}"/><stop offset=".12" stop-color="${t.liquid.hex}"/><stop offset="1" stop-color="${shade(t.liquid.hex, .55)}"/></linearGradient>
    <linearGradient id="${prefix}-cap" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#080909"/><stop offset=".18" stop-color="#30312F"/><stop offset=".42" stop-color="#161715"/><stop offset=".78" stop-color="#252624"/><stop offset="1" stop-color="#090A09"/></linearGradient>
    <linearGradient id="${prefix}-paper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4EFE5"/><stop offset=".56" stop-color="#EDE7DB"/><stop offset="1" stop-color="#E2DACA"/></linearGradient>
    <filter id="${prefix}-contact" x="-35%" y="-150%" width="170%" height="400%"><feGaussianBlur stdDeviation="7"/></filter>
    <filter id="${prefix}-labelShadow" x="-15%" y="-20%" width="130%" height="150%"><feGaussianBlur in="SourceAlpha" stdDeviation="2" result="blur"/><feOffset dy="2" result="offset"/><feComponentTransfer><feFuncA type="linear" slope=".16"/></feComponentTransfer><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <clipPath id="${prefix}-inside"><path d="M99 165H301L316 181V478L303 493H97L84 478V181Z"/></clipPath>
  </defs>
  <ellipse cx="200" cy="516" rx="116" ry="8" fill="#10191C" opacity=".24" filter="url(#${prefix}-contact)"/>
  <g id="matte-black-cylinder-cap">
    <ellipse cx="200" cy="62" rx="49" ry="12" fill="#30312F"/>
    <path d="M151 62v72c0 7 22 12 49 12s49-5 49-12V62Z" fill="url(#${prefix}-cap)"/>
    <ellipse cx="200" cy="134" rx="49" ry="12" fill="#111210"/>
    <ellipse cx="200" cy="62" rx="47" ry="10" fill="#292A28" stroke="#424340" stroke-width="1"/>
    <path d="M163 72v54M170 69v58" stroke="#85847F" stroke-opacity=".18" stroke-width="1.3"/>
  </g>
  <g id="cap-collar"><path d="M151 139h98v19h-98z" fill="#181917"/><path d="M153 141h94" stroke="#66655F" stroke-opacity=".4"/><path d="M155 155h90" stroke="#070808" stroke-width="2"/></g>
  <path d="M93 162 109 151h182l16 11 19 18v304l-17 20H91l-17-20V180z" fill="url(#${prefix}-glass)" stroke="url(#${prefix}-edge)" stroke-width="6"/>
  <path d="M100 165H300L316 181V478L303 493H97L84 478V181Z" fill="#FFFFFF" fill-opacity=".08" stroke="#E8E5DD" stroke-opacity=".34" stroke-width="1.4"/>
  <g clip-path="url(#${prefix}-inside)">
    <rect x="80" y="158" width="240" height="340" fill="${t.glass.tintHex}" opacity="${t.glass.tintOpacity * .30}"/>
    <path d="M80 ${liquidTop} Q200 ${liquidTop + 7} 320 ${liquidTop}V500H80Z" fill="url(#${prefix}-liquid)" opacity=".82"/>
    <path d="M86 ${liquidTop + 1} Q200 ${liquidTop + 9} 314 ${liquidTop + 1}" fill="none" stroke="#F4EBDD" stroke-opacity=".36" stroke-width="1.5"/>
    <path d="M88 186v274" stroke="#E8EAE5" stroke-opacity=".38" stroke-width="3.5"/>
    <path d="M100 176v285" stroke="#E8EAE5" stroke-opacity=".16" stroke-width="1.2"/>
    <path d="M308 178v284" stroke="#E8EAE5" stroke-opacity=".28" stroke-width="1.8"/>
    <path d="M299 173v294" stroke="${t.glass.tintHex}" stroke-opacity=".3" stroke-width="2"/>
    <path d="M128 169v60" stroke="#FFFFFF" stroke-opacity=".18" stroke-width="1"/>
  </g>
  <path d="M76 181 94 163v314l-18 4z" fill="url(#${prefix}-edge)" opacity=".4"/>
  <path d="m306 163 18 18v300l-18-4z" fill="url(#${prefix}-edge)" opacity=".36"/>
  <path d="M92 162h216" stroke="#E4E7E2" stroke-opacity=".32" stroke-width="1.5"/>
  <path d="M91 501h218" stroke="#C9CBC4" stroke-opacity=".56" stroke-width="2"/>
  <path d="M92 487 98 495H302L308 487V499L302 504H98L92 499Z" fill="${t.glass.tintHex}" opacity=".24"/><path d="M98 495h204" stroke="#D6D5CE" stroke-opacity=".38" stroke-width="1.2"/>
  <g filter="url(#${prefix}-labelShadow)">${labelMarkup(p, t, prefix)}</g>
</svg>
`;
};
const materialSvg = () => {
  const nocturne = data.treatments.nocturne, santal = data.treatments['santal-prive'], cafe = data.treatments['cafe-noir'];
  return `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 940" role="img" aria-labelledby="title desc">
<title id="title">NOIRÉ shared material and label detail studies</title><desc id="desc">Enlarged vector concept studies of clear and smoked beveled glass, colored liquid and level, a matte black cylindrical cap, and the simplified ivory label. Concept illustrations only.</desc>
<style>${fontCss('../../fonts/')} .head{font:400 46px 'NOIRE Display',Georgia,serif}.label{font:500 16px 'NOIRE Text',Arial,sans-serif;letter-spacing:2px}.note{font:400 18px 'NOIRE Text',Arial,sans-serif}.brand{font-size:31px;letter-spacing:5px}.house{font-size:10px;letter-spacing:3px}.name{font-size:30px}.line{font-size:14px}</style>
<defs>
 <linearGradient id="sheet-glass" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#E4E7E2" stop-opacity=".58"/><stop offset=".24" stop-color="#C7D0CB" stop-opacity=".22"/><stop offset=".78" stop-color="#FFFFFF" stop-opacity=".08"/><stop offset="1" stop-color="#E4E7E2" stop-opacity=".52"/></linearGradient>
 <linearGradient id="sheet-smoke" x1="0" y1="0" x2="1" y2="1"><stop stop-color="${nocturne.glass.tintHex}" stop-opacity=".06"/><stop offset="1" stop-color="${nocturne.glass.tintHex}" stop-opacity=".26"/></linearGradient>
 <linearGradient id="sheet-liquid" x1="0" y1="0" x2="0" y2="1"><stop stop-color="${shade(cafe.liquid.hex,1.18)}"/><stop offset="1" stop-color="${shade(cafe.liquid.hex,.52)}"/></linearGradient>
 <linearGradient id="sheet-cap" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#090A09"/><stop offset=".25" stop-color="#3B3C39"/><stop offset=".65" stop-color="#151614"/><stop offset="1" stop-color="#070808"/></linearGradient>
 <linearGradient id="sheet-paper" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#F4EFE5"/><stop offset="1" stop-color="#E2DACA"/></linearGradient>
 <filter id="sheet-blur"><feGaussianBlur stdDeviation="8"/></filter>
</defs>
<rect width="1440" height="940" fill="#EDE7DB"/>
<text x="76" y="82" class="label" fill="#5D5A53">B02.2 · MATERIAL STUDIES · FICTIONAL SVG CONCEPTS</text><text x="74" y="145" class="head" fill="#10191C">Light held by glass</text>
<g fill="none" stroke="#BFB7AA" stroke-width="1"><path d="M72 178h1296M72 584h1296M720 195v660"/></g>
<g transform="translate(90 210)">
 <text x="0" y="0" class="label" fill="#5D5A53">01 · THICK EDGE &amp; BEVEL</text>
 <path d="M36 47h212l20 20v191l-20 22H36l-20-22V67z" fill="url(#sheet-glass)" stroke="#AEB5B0" stroke-width="10"/>
 <path d="M49 58h187l18 17v174l-16 18H49l-17-18V75z" fill="url(#sheet-smoke)" stroke="#E8EAE5" stroke-opacity=".42" stroke-width="1.5"/>
 <path d="M40 68v176M48 64v180M250 70v169" stroke="#E8EAE5" stroke-opacity=".4" stroke-width="3"/>
 <text x="20" y="318" class="note" fill="#24231F">Nested edge lines imply weight,</text><text x="20" y="340" class="note" fill="#24231F">not a measured glass specification.</text>
</g>
<g transform="translate(766 210)">
 <text x="0" y="0" class="label" fill="#5D5A53">02 · LIQUID LEVEL &amp; TONE</text>
 <path d="M20 86q110-18 220 0v170H20z" fill="url(#sheet-liquid)" stroke="#E8EAE5" stroke-opacity=".4" stroke-width="4"/>
 <path d="M22 86q108-17 216 0" fill="none" stroke="#F1E6D8" stroke-width="2.5" stroke-opacity=".42"/>
 <path d="M22 87h216v170H22z" fill="url(#sheet-glass)" opacity=".52"/>
 <text x="20" y="318" class="note" fill="#24231F">Color and relative level are</text><text x="20" y="340" class="note" fill="#24231F">visual cues only; no volume implied.</text>
</g>
<g transform="translate(90 620)">
 <text x="0" y="0" class="label" fill="#5D5A53">03 · MATTE CYLINDRICAL CAP</text>
 <ellipse cx="150" cy="64" rx="112" ry="25" fill="#10191C" opacity=".18" filter="url(#sheet-blur)"/>
 <path d="M40 76v112q0 23 110 23t110-23V76z" fill="url(#sheet-cap)"/><ellipse cx="150" cy="76" rx="110" ry="24" fill="#2C2D2B" stroke="#555650" stroke-width="2"/><path d="M73 85v93M83 84v99" stroke="#C5C4BE" stroke-opacity=".17" stroke-width="3"/>
 <text x="20" y="252" class="note" fill="#24231F">Low-contrast tonal faces keep</text><text x="20" y="274" class="note" fill="#24231F">the cap matte rather than metallic.</text>
</g>
<g transform="translate(766 620)">
 <text x="0" y="0" class="label" fill="#5D5A53">04 · IVORY LABEL &amp; INK</text>
 <rect x="18" y="39" width="446" height="168" fill="url(#sheet-paper)" stroke="#C8C0B2"/>
 <rect x="18" y="39" width="5" height="168" fill="${santal.hex}"/>
 <text x="241" y="91" text-anchor="middle" class="brand" fill="#10191C">NOIRÉ</text><text x="241" y="115" text-anchor="middle" class="house" fill="#24231F">MAISON DE PARFUM</text><path d="M174 130h134" stroke="${santal.hex}"/>
 <text x="241" y="165" text-anchor="middle" class="name" fill="#10191C">Santal Privé</text><text x="241" y="188" text-anchor="middle" class="line" fill="#34342F">The quiet between gestures.</text>
</g>
</svg>
`;
};
mkdirSync(outDir, { recursive: true }); mkdirSync(detailDir, { recursive: true });
for (const p of data.products) {
  writeFileSync(resolve(outDir, `${p.slug}.svg`), bottleSvg(p), 'utf8');
  writeFileSync(resolve(detailDir, `${p.slug}-label.svg`), bottleSvg(p, '58 242 284 190', true), 'utf8');
}
writeFileSync(resolve(outDir, 'material-study.svg'), materialSvg(), 'utf8');
console.log(`Generated ${data.products.length} dimensional bottle SVGs, ${data.products.length} enlarged label crops, and one shared material-study sheet from the catalogue.`);
