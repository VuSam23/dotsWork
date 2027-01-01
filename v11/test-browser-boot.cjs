'use strict';
// Browser-style classic-script VM smoke, not real browser visual/UX test.
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const here=__dirname,dist=path.resolve(process.argv[2]||path.join(here,'../dist')),Old=require('../v09/legacy-engine.cjs');
const iconsPath=process.argv[3]||path.join(here,'../dist/icons.js');
const old=Old.fresh(),t=Date.UTC(2026,11,30,12);old.daily_review_cap=51;assert.equal(Old.apply(old,'v_anpai_01','listening','pass',t),'');
const original=JSON.stringify(old);
let stored=original,readCalls=0,writes=0,loaded=false,failWrite=false,warning=null,events={},sidecar={};
const elem={innerHTML:'',textContent:'',showModal(){this.open=true},close(){this.open=false},addEventListener(){},querySelector(){return null},setAttribute(k,v){this[k]=v},before(x){warning=x},append(){},remove(){if(warning===this)warning=null},dataset:{}};
const main={...elem},settings={...elem};
const fakeDoc={
 querySelector(s){if(s==='main')return main;if(s==='.tools button')return settings;return elem},
 querySelectorAll(){return []},getElementById(id){return id==='storage-warning'?warning:null},addEventListener(){},
 createElement(tag){return {...elem,dataset:{},tagName:tag}},
 body:{appendChild(script){assert.equal(readCalls,0,'App must not read storage before async FSRS ready');assert.match(script.src,/^app\.js\?v=/);vm.runInContext(read('app.js'),context);loaded=true;script.onload()}}
};
const ctx={assert,fs,console,crypto:crypto.webcrypto,TextEncoder,TextDecoder,document:fakeDoc,window:{setInterval(){},addEventListener(k,fn){events[k]=fn}},localStorage:{getItem(k){if(k!=='hanzi-lab:study')return sidecar[k]??null;readCalls++;return stored},setItem(k,v){if(failWrite)throw Error('quota');if(k!=='hanzi-lab:study'){sidecar[k]=v;return}writes++;stored=v}},location:{hash:''},lucide:{...require(iconsPath),createElement(node){assert(node);return {outerHTML:'<svg></svg>'}}},setTimeout(){},clearTimeout(){}};
const read=f=>fs.readFileSync(path.join(dist,f),'utf8'),context=vm.createContext(ctx);
(async()=>{
 for(const f of ['vendor-fsrs-6.0.1.js','lesson.js','catalog.js','scheduler.js','book.js','library.js','fsrs-boot.js'])vm.runInContext(read(f),context,{filename:f});
 assert.equal(readCalls,0);assert.equal(settings.disabled,true);assert.equal(loaded,false);
 await vm.runInContext('Engine.ready',context);await new Promise(resolve=>setImmediate(resolve));
 assert(loaded);assert.equal(settings.disabled,false);assert.equal(readCalls,1);assert.equal(writes,0);
 assert.equal(vm.runInContext('state.schema_version',context),'0.6.0');assert.equal(vm.runInContext('state.daily_review_cap',context),51);
 assert.equal(vm.runInContext('state.records.v_anpai_01.listening.due',context),old.records.v_anpai_01.listening.due);
 assert.equal(stored,original);
 // Actual eligible review can be recorded, saving new schema.
 vm.runInContext("assert.equal(Engine.apply(state,'v_anpai_01','listening','pass',state.records.v_anpai_01.listening.due),'');assert(save())",context);
 assert.notEqual(stored,original);const good=stored;assert.equal(JSON.parse(good).migration.per_review_log.length,1);
 // Simulate storage failure: last saved profile must remain untouched; warning shown.
 failWrite=true;
 vm.runInContext("assert.equal(Engine.apply(state,'v_anpai_01','production','pass',Date.UTC(2027,0,1,12)),'');assert(!save());assert(unsavedProgress);assert(!persisted)",context);
 assert.equal(stored,good);assert(warning);assert.match(warning.textContent,/Xuất hồ sơ/);
 assert.equal(vm.runInContext('state.migration.per_review_log.length',context),2);
 let prevented=false;events.beforeunload({preventDefault(){prevented=true}});assert(prevented);
 failWrite=false;vm.runInContext('assert(save());assert(!unsavedProgress);assert(persisted)',context);
 assert.equal(warning,null);assert.equal(JSON.parse(stored).migration.per_review_log.length,2);
 console.log('PASS browser-style UMD + async classic boot, actual catalog+app initialization, old custom cap and due retained, record/save, simulated quota failure leaves prior persisted bytes intact with export warning');
})().catch(e=>{console.error(e);process.exitCode=1});
