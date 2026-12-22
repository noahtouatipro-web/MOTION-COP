// Aperçu PNG des 3 faces + repère. node apercu.js
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const o=path.join(__dirname,'..'),b=await chromium.launch();
const L=['1-recto-gagnant/galzin-ticket-recto-gagnant-vectorise','2-recto-perdant/galzin-ticket-recto-perdant-vectorise','3-verso/galzin-ticket-verso-vectorise','repere-hologramme-NE-PAS-IMPRIMER'];
const v=[];for(const n of L){const s=fs.readFileSync(path.join(o,n+'.svg'),'utf8').replace(/<\?xml.*?\?>/,'');v.push(s);
}
const p=await b.newPage({viewport:{width:1100,height:740},deviceScaleFactor:2});
await p.setContent('<style>body{margin:20px;background:#ddd;display:grid;grid-template-columns:1fr 1fr;gap:20px}svg{width:100%;height:auto;display:block}</style>'+v.map((s,i)=>'<div>'+s.replace(/id="(Cuivre|OrangeRouge|Turquoise)"/g,`id="$1${i}"`).replace(/url\(#(\w+)\)/g,`url(#$1${i})`)+'</div>').join(''));
await p.screenshot({path:path.join(o,'apercu.png')});await b.close()})()
