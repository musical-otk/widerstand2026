// 원형 대출 도장 3종 — SVG 문자열을 만든다. (n = 숫자)
const INK = '#8A4A40';
function inkDefs(id, seed){
  return `<defs>
  <filter id="ink${id}" x="-10%" y="-10%" width="120%" height="120%">
    <feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="${seed}" result="n"/>
    <feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -1.6 1.9" result="m"/>
    <feComposite in="SourceGraphic" in2="m" operator="in" result="t"/>
    <feTurbulence type="fractalNoise" baseFrequency="0.05" seed="${seed+3}" result="w"/>
    <feDisplacementMap in="t" in2="w" scale="1.6"/>
  </filter>
  <linearGradient id="pr${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".62"/><stop offset=".55" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>
  <mask id="mk${id}"><rect x="0" y="0" width="200" height="200" fill="url(#pr${id})"/></mask>
  <path id="t${id}" d="M 26 100 A 74 74 0 0 1 174 100"/>
  <path id="b${id}" d="M 16.5 100 A 83.5 83.5 0 0 0 183.5 100"/>
  </defs>`;
}
function sabres(){ // 엇갈린 사브르 (선 그림)
  const one = (flip)=>`<g transform="${flip?'translate(200,0) scale(-1,1)':''}">
    <circle cx="72.5" cy="54.5" r="2.2" fill="${INK}" stroke="none"/>
    <line x1="74" y1="56" x2="81" y2="63" stroke-width="3.2" stroke-linecap="round"/>
    <path d="M 75 67 Q 83 74 90 63 L 86 59" stroke-width="1.5"/>
    <line x1="84" y1="60" x2="78" y2="66" stroke-width="2"/>
    <path d="M 81 63 Q 104 84 124 108" stroke-width="1.9" stroke-linecap="round"/></g>`;
  return `<g fill="none" stroke="${INK}">${one(false)}${one(true)}</g>`;
}
function stamp(kind, n, opt={}){
  const id = kind + (opt.uid||'');
  const rot = opt.rot ?? -9;
  const font = kind==='c' ? "Special Elite" : "Courier Prime";
  const fw = kind==='c' ? 400 : 700;
  const top = opt.top || 'CHECKED OUT';
  const bot = opt.bot || (kind==='b' ? 'WIDERSTAND' : 'EID ARCHIVE · 1938');
  let rings, center;
  if (kind==='a'){
    rings = `<circle cx="100" cy="100" r="91" stroke-width="3.2"/><circle cx="100" cy="100" r="86.5" stroke-width="1"/><circle cx="100" cy="100" r="62" stroke-width="1.4"/>`;
    center = `<text x="100" y="114" font-size="50" font-weight="700" text-anchor="middle" font-family="${font}">${n}</text>
      <line x1="72" y1="124" x2="128" y2="124" stroke="${INK}" stroke-width="1"/>
      <text x="100" y="137" font-size="10.5" letter-spacing="3" text-anchor="middle" font-family="${font}">TIMES</text>
      <line x1="72" y1="78" x2="128" y2="78" stroke="${INK}" stroke-width="1"/>`;
  } else if (kind==='d'){
    rings = `<circle cx="100" cy="100" r="91" stroke-width="3.2"/><circle cx="100" cy="100" r="86.5" stroke-width="1"/><circle cx="100" cy="100" r="67" stroke-width="1.4"/>`;
    center = `<g transform="translate(100 70) scale(.6) translate(-100 -82)">${sabres().replace(/stroke-width="([\d.]+)"/g,(m,w)=>`stroke-width="${(w*1.9).toFixed(1)}"`)}</g>
      <text x="100" y="131" font-size="54" font-weight="700" text-anchor="middle" font-family="${font}">${n}</text>
      <text x="100" y="149" font-size="10" letter-spacing="3" text-anchor="middle" font-family="${font}">TIMES</text>`;
  } else if (kind==='b'){
    rings = `<circle cx="100" cy="100" r="91" stroke-width="3"/><circle cx="100" cy="100" r="62" stroke-width="1.4"/>`;
    center = sabres() + `<text x="100" y="146" font-size="36" font-weight="700" text-anchor="middle" font-family="${font}">${n}</text>`;
  } else {
    rings = `<circle cx="100" cy="100" r="91" stroke-width="3.4"/><circle cx="100" cy="100" r="62" stroke-width="1.6" stroke-dasharray="34 5 12 4 46 6 20 5 40 7"/>`;
    center = `<text x="100" y="112" font-size="48" text-anchor="middle" font-family="${font}">${n}</text>
      <text x="100" y="134" font-size="11" letter-spacing="2.6" text-anchor="middle" font-family="${font}">TIMES</text>`;
  }
  return `<svg width="200" height="200" viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">${inkDefs(id, opt.seed||7)}
  <g transform="rotate(${rot} 100 100)" mask="url(#mk${id})"><g filter="url(#ink${id})" fill="none" stroke="${INK}" opacity=".93">
  ${rings}
  <g fill="${INK}" stroke="none" font-family="${font}" font-weight="${fw}">
   <text font-size="14.5" letter-spacing="3.4"><textPath href="#t${id}" startOffset="50%" text-anchor="middle">${top}</textPath></text>
   <text font-size="12" letter-spacing="2.6"><textPath href="#b${id}" startOffset="50%" text-anchor="middle">${bot}</textPath></text>
   <text x="21" y="104" font-size="10" text-anchor="middle">★</text><text x="179" y="104" font-size="10" text-anchor="middle">★</text>
   ${center}
  </g></g></g></svg>`;
}
