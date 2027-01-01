'use strict';const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const drills=JSON.parse(fs.readFileSync('v13/writing.json','utf8'));
const app=fs.readFileSync('dist/app.js','utf8'),html=fs.readFileSync('dist/luyen-noi-viet.html','utf8');
const main=vm.runInNewContext(app.slice(app.indexOf('const frames='),app.indexOf('function selectDrill('))+'\nevaluateDrill');
const lab=vm.runInNewContext(html.slice(html.indexOf('const norm='),html.indexOf('let mode='))+'\nevaluate');
const group=[
 [6,['CHONG2','chóng'],['chong1','chong4','zhong2','chong','chóng4','chóńg']],
 [7,['ZHONG4','zhòng'],['zhong2','zhong3','chong4','zhong','zhòng2','zhóńg']],
 [15,['shú - chín','shu2 : chín'],['shu3, chín','shu4, chín','shú - quen thuộc','shu2','shù, chín','shu2, sống']],
 [25,['SHU3','shǔ'],['shu1','shu2','shu4','shu','shǔ2','shú3']],
 [26,['TAN2','tán'],['tan1','tan4','dan3','tan','tán4','tań2']],
 [31,['sheng1 - sống','shēng: chưa chín'],['sheng3,sống','sheng4,chưa chín','sheng1,chín','sheng1','shēng, sinh ra','shēng4, sống']],
 [32,['JIA3','jiǎ'],['jia1','jia2','jia4','jia','jiǎ4','jià3']],
 [33,['sheng3 - tỉnh','shěng: tỉnh'],['sheng1,tỉnh','sheng4,tỉnh','sheng3,tiết kiệm','sheng3','shěng, phản tỉnh','shěng1,tỉnh']]
];
let positive=0,negative=0,typedWrong=0,dependent=0;
for(const [i,good,bad] of group){const d={...drills[i-1],kind:'audit_probe'};for(const v of good){const a=main(d,v),b=lab(d,v);assert(['correct','variant'].includes(a.status),`${d.id} ${v}: correct variant not recognized ${JSON.stringify(a)}`);assert.equal(a.status,b.status);positive++}for(const v of bad){const a=main(d,v),b=lab(d,v);assert(!['correct','variant'].includes(a.status),`${d.id} ${v}: false positive`);assert.equal(a.status,b.status);negative++;if(a.status==='incorrect')typedWrong++;else dependent++}}
for(const [i,v] of [[6,'chong1'],[7,'zhong2'],[15,'shu3,chín'],[25,'shu2'],[26,'tan4'],[31,'sheng3,sống'],[32,'jia2'],[33,'sheng1,tỉnh']]){const d={...drills[i-1],kind:'audit_probe'};assert.equal(main(d,v).status,'incorrect',`${d.id}: clearly incorrect tone needs explicit feedback`)}
console.log(`PASS ${positive} safe variants, ${negative} rejected false-positive candidates, ${typedWrong} explicit wrong-tone/known mistakes, ${dependent} review/malformed/missing, engine parity`)
