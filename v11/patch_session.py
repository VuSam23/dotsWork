from pathlib import Path
P=Path('dist/app.js'); s=P.read_text()
def replace(old,new):
 global s
 if s.count(old)!=1:raise SystemExit('app expected unique: '+old[:100]+' count '+str(s.count(old)))
 s=s.replace(old,new,1)
replace('let packIndex=0,readingChoice={},practiceShow={rewrite:false,speaking:false}', 'let packIndex=1,readingChoice={},practiceShow={rewrite:false,speaking:false}')
replace("talkPacks.map((x,i)=>[i,escapeHTML(x.topic)])","talkPacks.map((x,i)=>[i,escapeHTML(i===0?'Gói mẫu cũ (chỉ hội thoại) · '+x.topic:x.topic)])")
replace("'Mẫu công xưởng · TTS tổng hợp'","'Gói mẫu cũ · TTS tổng hợp, không có bài đọc/viết/nói'")
replace('<textarea rows="2" placeholder="Viết câu của bạn…" aria-label="Câu viết lại"></textarea>','<textarea id="contextRewriteDraft" rows="2" placeholder="Viết câu của bạn…" aria-label="Câu viết lại">${escapeHTML(contextDraft(pack.pack_id))}</textarea>')
replace(" if(id==='draft')draft=value", " if(id==='contextRewriteDraft'){saveContextDraft(currentPack().pack_id,value);return}\n if(id==='draft')draft=value")
replace("case 'flip':back=!back;break","case 'flip':flipStudyCard();break\n case 'session-recall':sessionRecall();return")
replace("e.preventDefault();back=!back;render()","e.preventDefault();flipStudyCard();render()")
replace("cards?btn('flip',I('RotateCw')+(back?'Mặt trước':'Lật thẻ'),'primary'):answer?", "cards?(session?.phase===1&&!session.done&&back&&session.activeNew===w.id?btn('session-recall','Bắt đầu truy hồi: Nghe','primary')+btn('flip','Lật lại','outline'):btn('flip',I('RotateCw')+(back?'Mặt trước':'Lật thẻ'),'primary')):answer?")
replace("const controls=`<div class=\"controls\">","const controls=`<div class=\"controls\">") if False else None
# Separated local UI state. No mutation of Engine schema or FSRS records.
replace("let grammarUnit=0,grammarDrill=0,grammarDraft='',grammarReveal=false,frontHint=false", """let grammarUnit=0,grammarDrill=0,grammarDraft='',grammarReveal=false,frontHint=false
const activityStorageKey='hanzi-lab:session-v11';
let localActivity={seen:{},drafts:{}};
try{const raw=JSON.parse(localStorage.getItem(activityStorageKey)||'null');if(raw&&typeof raw==='object'){
 if(raw.seen&&typeof raw.seen==='object')for(const [id,date] of Object.entries(raw.seen))if(known.has(id)&&typeof date==='string'&&/^\\d{4}-\\d{2}-\\d{2}$/.test(date))localActivity.seen[id]=date;
 if(raw.drafts&&typeof raw.drafts==='object')for(const [id,value] of Object.entries(raw.drafts))if(talkPacks.some(p=>p.pack_id===id)&&typeof value==='string'&&value.length<=50000)localActivity.drafts[id]=value;
}}catch{}
function persistActivity(){try{localStorage.setItem(activityStorageKey,JSON.stringify(localActivity));return true}catch{return false}}
function contextDraft(id){return localActivity.drafts[id]||''}
function saveContextDraft(id,value){if(!talkPacks.some(p=>p.pack_id===id))return;localActivity.drafts[id]=String(value);if(!persistActivity())toast('Nháp giữ trong phiên này; trình duyệt không lưu được.')}
function todayKey(){return Engine.iso(Date.now())}
function markSessionViewed(id){if(!session||session.done||session.phase!==1||session.activeNew!==id)return;if(localActivity.seen[id]!==todayKey()){localActivity.seen[id]=todayKey();if(!persistActivity())toast('Đã xem trong phiên; trình duyệt không lưu được trạng thái.')}} 
function flipStudyCard(){back=!back;if(back)markSessionViewed(state.id)}
function sessionRecall(){if(!session||session.done||session.phase!==1||session.activeNew!==state.id||!back)return;markSessionViewed(state.id);choose(state.id,'listening')}""")
replace("const sessionRemaining=()=>!session?0:Math.max(0,session.paused?session.remaining:session.deadline-Date.now())", """const sessionRemainingRaw=()=>!session?0:session.paused?session.remaining:session.deadline-Date.now()
const sessionRemaining=()=>Math.max(0,sessionRemainingRaw())
const sessionOvershoot=()=>Math.max(0,-sessionRemainingRaw())""")
replace("const clockText=ms=>{const sec=Math.ceil(ms/1000);return Math.floor(sec/60)+':'+String(sec%60).padStart(2,'0')}", """const clockText=ms=>{const sec=Math.ceil(ms/1000);return Math.floor(sec/60)+':'+String(sec%60).padStart(2,'0')}
const sessionClockLabel=()=>sessionOvershoot()>0?'+'+clockText(sessionOvershoot()):clockText(sessionRemaining())""")
replace("clockText(session.elapsed)+'. Kết quả FSRS", "clockText(session.elapsed)+' (vượt '+clockText(session.overshoot||0)+'). Kết quả FSRS")
replace("clockText(sessionRemaining())+'</strong>", "sessionClockLabel()+'</strong>")
replace("btn('session-new','Mục mới khác','outline')","btn('session-new','Bỏ qua / mục khác','outline')")
replace("if(el)el.textContent=clockText(sessionRemaining())","if(el)el.textContent=sessionClockLabel()")
start=s.index('function sessionNew(){');end=s.index('function enterSessionPhase',start)
s=s[:start]+"""function sessionNew(){
 if(!session||session.done||session.phase!==1)return
 sessionDrill=false;session.activeNew=null
 const q=queueForDay(),today=todayKey()
 if(sessionRemaining()<=0||q.left<=0){sessionDrill=true;render();return}
 // Complete a genuinely answered first skill before taking a new item.
 const second=q.second.find(e=>!session.seen.has(e.w.id)&&q.plan.some(p=>p.w.id===e.w.id&&p.mode===e.mode))
 if(second){session.activeNew=second.w.id;session.seen.add(second.w.id);choose(second.w.id,second.mode);return}
 const seenToday=new Set([...Object.entries(localActivity.seen).filter(([,d])=>d===today).map(([id])=>id),...(q.log.introduced||[])]);
 const candidate=all.filter(w=>(Engine.isCore(w)||Engine.isOpted(state,w.id))&&!state.records[w.id]&&!session.seen.has(w.id)&&!Engine.check(state,w.id,'listening')).sort((a,b)=>Number(Engine.isOpted(state,b.id))-Number(Engine.isOpted(state,a.id))||(a.simOrder??1e9)-(b.simOrder??1e9))
 const mayIntroduce=q.newLeft>0&&q.plan.some(e=>!state.records[e.w.id]);
 let next=null;
 if(mayIntroduce&&seenToday.size<state.daily_new_cap)next=candidate.find(w=>!localActivity.seen[w.id])||candidate.find(w=>localActivity.seen[w.id]!==today)||null;
 if(!next&&mayIntroduce)next=candidate.find(w=>localActivity.seen[w.id]===today)||null;
 if(next){session.activeNew=next.id;session.seen.add(next.id);choose(next.id,'cards');return}
 toast('Đã đủ mục mới theo giới hạn. Có thể tự luyện hoặc sang nghe/đọc.');sessionDrill=true;render()
}
"""+s[end:]
replace("session.phase=i;session.paused=false;session.remaining=sessionPhases[i].minutes*60000;session.deadline=Date.now()+session.remaining;sessionDrill=false","session.phase=i;session.paused=false;session.remaining=sessionPhases[i].minutes*60000;session.deadline=Date.now()+session.remaining;sessionDrill=false;session.activeNew=null")
replace("session={phase:0,paused:false,deadline:0,remaining:0,elapsed:0,seen:new Set(),done:false}","session={phase:0,paused:false,deadline:0,remaining:0,elapsed:0,overshoot:0,seen:new Set(),activeNew:null,done:false}")
replace("session.elapsed+=sessionPhases[session.phase].minutes*60000-sessionRemaining();", "session.elapsed+=Math.max(0,sessionPhases[session.phase].minutes*60000-sessionRemainingRaw());session.overshoot+=sessionOvershoot();")
replace("session.remaining=sessionRemaining();session.paused=true","session.remaining=sessionRemainingRaw();session.paused=true")
P.write_text(s)
P=Path('dist/library.js');s=P.read_text()
replace(" const c=state.records[id][m],next=session", " if(typeof recordMicroFromParent==='function')recordMicroFromParent(id,m,result);\n const c=state.records[id][m],next=session")
replace(" save()\n if(next)choose(next.w.id,next.mode)", """ save()
 if(session&&!session.done&&session.phase===1&&session.activeNew===id){
  if(m==='listening'&&!state.records[id]?.production&&!Engine.check(state,id,'production')){choose(id,'production');toast('Đã ghi nghe thật. Tiếp tục tự dịch.');return}
  if(m==='production'&&!state.records[id]?.listening&&!Engine.check(state,id,'listening')){choose(id,'listening');toast('Đã ghi dịch thật. Tiếp tục tự nghe.');return}
  sessionNew();toast('Đã ghi lượt trả lời thật.');return
 }
 if(next)choose(next.w.id,next.mode)""")
P.write_text(s)
print('v1.1 session/drafts patch applied')
