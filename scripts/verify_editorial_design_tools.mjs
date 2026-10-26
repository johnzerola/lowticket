// Smoke test local colour, font, icon and SVG dependencies, without cloud APIs.
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const runtime = path.join(root, '.data/tools/editorial-design');
const require = createRequire(path.join(runtime, 'package.json'));
const chroma = require('chroma-js');
const colors = require('@radix-ui/colors');
const satoriModule = require('satori');
const satori = satoriModule.default || satoriModule;
const ratio = chroma.contrast('#163D36', '#F5F0E7');
if (ratio < 4.5 || !colors.green.green9) throw new Error('Colour dependency check failed');
const icon = path.join(runtime, 'node_modules/lucide-static/icons/lock.svg');
if (!fs.readFileSync(icon, 'utf8').includes('<svg')) throw new Error('Lucide lock icon missing');
const fontsDir = path.join(runtime, 'node_modules/@fontsource/fraunces/files');
const fontCount = fs.readdirSync(fontsDir).filter(p => /\.woff2?$/.test(p)).length;
if (!fontCount) throw new Error('Fontsource files missing');
const font = fs.readFileSync('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf');
const svg = await satori({type: 'div', props: {style: {display: 'flex', alignItems: 'center', padding: 30,
  width: '100%', height: '100%', background: '#F5F0E7', color: '#163D36', fontFamily: 'DejaVu', fontSize: 28},
  children: 'Amostra editorial · BrandOS'}}, {width: 600, height: 120, fonts: [{name: 'DejaVu', data: font, weight: 400, style: 'normal'}]});
const output = path.join(root, '.data/artifacts/rotina21-toolchain/editorial-label.svg');
fs.writeFileSync(output, svg);
const report = {status: 'passed', chroma_contrast: ratio, radix_palette_loaded: true,
  lucide_lock_svg_found: true, fontsource_font_files: fontCount, satori_svg_generated: true,
  cover_modified: false, svg_font: 'DejaVu Sans (existing licensed local font)'};
fs.writeFileSync(path.join(root, 'market_research/2026-10-21/editorial_additions/design_runtime.json'), JSON.stringify(report, null, 2));
console.log(JSON.stringify(report));
