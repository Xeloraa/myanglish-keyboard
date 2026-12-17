// Generate the README's schematic (not a device screenshot).
function draw(theme){
 const dark=theme==="dark", p=dark?{bg:"#161e26",panel:"#1e2a34",key:"#2a3945",line:"#415563",ink:"#dce5e6",muted:"#a6bac2",accent:"#e2acbb",active:"#59414e"}:{bg:"#f4efe7",panel:"#e4e8e4",key:"#fffaf1",line:"#a7b7b7",ink:"#354b53",muted:"#566e75",accent:"#93566e",active:"#ecd2dc"};
 const a=[], esc=s=>s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
 const rect=(x,y,w,h,fill,stroke="none",rx=0)=>a.push(`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${fill}" stroke="${stroke}"/>`);
 const label=(x,y,s,size=12,color=p.ink,anchor="start",font="monospace")=>a.push(`<text x="${x}" y="${y}" fill="${color}" font-family="${font}" font-size="${size}" text-anchor="${anchor}">${esc(s)}</text>`);
 const line=(x,y,X,Y)=>a.push(`<path d="M${x} ${y}L${X} ${Y}" stroke="${p.line}" fill="none"/>`);
 rect(0,0,760,272,p.bg);rect(22,23,430,226,p.panel,p.line,9);
 label(38,44,"01 / LATIN INPUT",10,p.muted);rect(38,54,398,29,p.bg,p.line,4);label(50,73,"mingalarpar",15,p.ink);line(160,61,160,77);
 rect(38,89,398,25,p.active,"none",4);label(48,105,"candidate bar",10,p.accent);label(424,105,"01   02   03",10,p.accent,"end");
 const rows=["Q W E R T Y U I O P","A S D F G H J K L","shift Z X C V B N M del"].map(s=>s.split(" "));
 rows.forEach((r,i)=>r.forEach((k,j)=>{let x=38+(10-r.length)*20+j*40,y=122+i*28;rect(x,y,36,24,p.key,p.line,4);label(x+18,y+16,k,11,p.ink,"middle","sans-serif");}));
 let x=38;for(const [k,w] of [["123",52],[",",38],["space",210],[".",38],["enter",44]]){rect(x,206,w,25,p.key,p.line,4);label(x+w/2,223,k,11,p.ink,"middle","sans-serif");x+=w+4;}
 label(482,40,"02 / OFFLINE ENGINE",10,p.muted);
 const steps=[["normalize","Latin text"],["lookup + search","lexicon / token paths"],["rank","merge candidates"]];
 steps.forEach(([t,s],i)=>{let y=54+i*57;rect(482,y,252,44,p.panel,p.line,5);label(495,y+17,t,13,p.ink);label(495,y+32,s,10,p.muted);if(i<2){line(608,y+44,608,y+57);a.push(`<path d="M604 ${y+52}l4 5 4 -5" fill="none" stroke="${p.line}"/>`);}});
 line(608,212,608,226);label(608,244,"Burmese Unicode candidates",12,p.accent,"middle");
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 272" width="760" height="272"><title>Myanglish keyboard and offline candidate engine schematic</title><desc>Latin keyboard input passes through normalization, dictionary and token search, and ranking to Burmese Unicode candidates. Illustration, not a device screenshot.</desc>${a.join("")}</svg>\n`;
}
const fs = require('node:fs');
const path = require('node:path');
for (const theme of ['light','dark']) fs.writeFileSync(path.join(__dirname, `keyboard-${theme}.svg`), draw(theme));
