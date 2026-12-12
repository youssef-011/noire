import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const source = resolve(root, 'data/catalogue/signature-collection.json');
const outDir = resolve(root, 'assets/brand/products/signature-collection');
const data = JSON.parse(readFileSync(source, 'utf8'));
const fail = (message) => { throw new Error(message); };
const unique = (values) => new Set(values).size === values.length;
const collectionIds = new Set(data.collections.map((x) => x.id));
const productIds = data.products.map((x) => x.id);
const slugs = data.products.map((x) => x.slug);
if (data.products.length !== 12 || !unique(productIds) || !unique(slugs)) fail('Expected twelve products with unique IDs and slugs.');
if (!unique(data.collections.map((x) => x.id))) fail('Collection IDs must be unique.');
for (const p of data.products) {
  if (!collectionIds.has(p.collectionId)) fail(`${p.id}: unknown collection ${p.collectionId}`);
  if (!data.treatments[p.treatmentId]) fail(`${p.id}: unknown treatment ${p.treatmentId}`);
  const noteIds = p.signatureNotes.map((n) => n.id);
  if (noteIds.length !== 3 || !unique(noteIds)) fail(`${p.id}: expected three distinct signature notes.`);
  const refs = [...p.scentPyramid.top, ...p.scentPyramid.heart, ...p.scentPyramid.base];
  if (refs.length !== noteIds.length || !unique(refs) || refs.some((id) => !noteIds.includes(id))) fail(`${p.id}: pyramid references must use each defined note exactly once.`);
}
const esc = (value) => String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;').replaceAll("'", '&apos;');
const fontFace = `
  @font-face { font-family: 'NOIRE Display'; src: url('../../fonts/CormorantGaramond%5Bwght%5D.ttf') format('truetype'); font-style: normal; font-weight: 300 700; }
  @font-face { font-family: 'NOIRE Text'; src: url('../../fonts/Manrope%5Bwght%5D.ttf') format('truetype'); font-style: normal; font-weight: 200 800; }
  .brand { font: 400 25px 'NOIRE Display', Georgia, serif; letter-spacing: 4.2px; }
  .house { font: 500 8px 'NOIRE Text', Arial, sans-serif; letter-spacing: 2.45px; }
  .name { font: 400 23px 'NOIRE Display', Georgia, serif; letter-spacing: 1.3px; }
  .line { font: italic 400 12px 'NOIRE Display', Georgia, serif; }
  .notes { font: 400 8px 'NOIRE Text', Arial, sans-serif; letter-spacing: .35px; }
  .family { font: 500 7px 'NOIRE Text', Arial, sans-serif; letter-spacing: 1.15px; }
`;
const svgFor = (p) => {
  const treatment = data.treatments[p.treatmentId];
  const title = `${p.name} — fictional NOIRÉ bottle study`;
  const notes = p.signatureNotes.map((n) => n.name).join(' · ');
  const family = p.olfactoryFamily.toLocaleUpperCase('en');
  return `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 620" role="img" aria-labelledby="title desc">
  <title id="title">${esc(title)}</title>
  <desc id="desc">Fictional bottle concept for ${esc(p.name)}. Shared thick rectangular glass, matte black cylindrical cap, ivory label, and ${esc(treatment.name)} accent. No size or commercial specification is implied.</desc>
  <style>${fontFace}</style>
  <g id="matte-black-cylindrical-cap">
    <rect x="151" y="62" width="98" height="76" rx="18" fill="#171817"/>
    <ellipse cx="200" cy="67" rx="49" ry="12" fill="#242523"/>
    <path d="M164 79v45" stroke="#333430" stroke-width="2"/>
  </g>
  <rect x="145" y="132" width="110" height="23" fill="#24231F"/>
  <path d="M83 158h234l12 16v320l-13 16H84l-13-16V174z" fill="#D5D0C7" stroke="#B8B2A7" stroke-width="5"/>
  <path d="M90 164h220v324H90z" fill="#EDE7DB" stroke="#F8F5EF" stroke-width="3"/>
  <path d="M93 382h214v104H93z" fill="${treatment.hex}" opacity=".12"/>
  <path d="M95 169v308" stroke="#FFFFFF" stroke-opacity=".68" stroke-width="3"/>
  <path d="M304 169v308" stroke="#8B877F" stroke-opacity=".34" stroke-width="2"/>
  <g id="ivory-fragrance-label">
    <rect x="96" y="226" width="208" height="184" fill="#EDE7DB" stroke="#D6D0C5" stroke-width="1"/>
    <rect x="96" y="226" width="5" height="184" fill="${treatment.hex}"/>
    <text class="brand" x="200" y="265" text-anchor="middle" fill="#10191C">NOIRÉ</text>
    <text class="house" x="200" y="285" text-anchor="middle" fill="#24231F">MAISON DE PARFUM</text>
    <path d="M150 300h100" stroke="${treatment.hex}" stroke-width="1"/>
    <text class="name" x="200" y="333" text-anchor="middle" fill="#10191C">${esc(p.name)}</text>
    <text class="line" x="200" y="358" text-anchor="middle" fill="#24231F">${esc(p.tagline)}</text>
    <text class="family" x="200" y="383" text-anchor="middle" fill="#24231F">${esc(family)}</text>
    <text class="notes" x="200" y="398" text-anchor="middle" fill="#24231F">${esc(notes)}</text>
  </g>
</svg>
`;
};
mkdirSync(outDir, { recursive: true });
for (const product of data.products) writeFileSync(resolve(outDir, `${product.slug}.svg`), svgFor(product), 'utf8');
console.log(`Generated ${data.products.length} editable bottle-study SVGs from ${source}.`);
