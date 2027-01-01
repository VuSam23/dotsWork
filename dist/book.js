
const originalGrammar=new Map(db.grammar.map(g=>[g.id,g]))
db.grammar=HS.grammar?.length?HS.grammar:[...originalGrammar.values()]
for(const [id,ex] of Object.entries(HS.grammar_ex||{}))db.ex[id]=ex
const aiPatch=id=>{const a=HS.v05?.vocab?.[id],b=HS.v09?.vocab?.[id];return b?{...a,...b}:a}
const aiReady=id=>Boolean(aiPatch(id)?.ready_for_study&&aiPatch(id)?.meaning_vi)
const aiExample=id=>HS.v05?.examples?.[id]
// L-14: new optional examples, not replacements or mapped TTS. AI draft, not native reviewed.
const extraExamples={"v_hsk25_1001":{"zh":"啊，我终于明白了！","pinyin":"Ā, wǒ zhōngyú míngbai le!","vi":"À, cuối cùng tôi cũng hiểu rồi!","native_reviewed":false},"v_hsk25_1924":{"zh":"孩子在车上睡着了。","pinyin":"Háizi zài chē shàng shuìzháo le.","vi":"Đứa trẻ đã ngủ thiếp đi trên xe.","native_reviewed":false},"v_hsk25_1771":{"zh":"作为组长，他要听大家的意见。","pinyin":"Zuòwéi zǔzhǎng, tā yào tīng dàjiā de yìjiàn.","vi":"Với tư cách là trưởng nhóm, anh ấy phải nghe ý kiến của mọi người.","native_reviewed":false},"v_hsk25_1703":{"zh":"我快累死了，想休息一下。","pinyin":"Wǒ kuài lèisǐ le, xiǎng xiūxi yíxià.","vi":"Tôi mệt muốn chết, muốn nghỉ một chút.","native_reviewed":false},"v_hsk25_1220":{"zh":"雨停了，地面还没干。","pinyin":"Yǔ tíng le, dìmiàn hái méi gān.","vi":"Mưa đã tạnh, mặt đất vẫn chưa khô.","native_reviewed":false},"v_hsk25_1183":{"zh":"我喜欢安静，而他喜欢热闹。","pinyin":"Wǒ xǐhuan ānjìng, ér tā xǐhuan rènao.","vi":"Tôi thích yên tĩnh, còn anh ấy thích náo nhiệt.","native_reviewed":false},"v_hsk25_1473":{"zh":"我还有两句话想说。","pinyin":"Wǒ hái yǒu liǎng jù huà xiǎng shuō.","vi":"Tôi còn hai câu muốn nói.","native_reviewed":false},"v_hsk25_1534":{"zh":"嗯，我同意你的看法。","pinyin":"Ǹg, wǒ tóngyì nǐ de kànfǎ.","vi":"Ừ, tôi đồng ý với quan điểm của bạn.","native_reviewed":false},"v_hsk25_1147":{"zh":"店里卖水果、面包等食品。","pinyin":"Diàn lǐ mài shuǐguǒ, miànbāo děng shípǐn.","vi":"Cửa hàng bán thực phẩm như hoa quả, bánh mì, vân vân.","native_reviewed":false},"v_hsk25_1135":{"zh":"她想当一名护士。","pinyin":"Tā xiǎng dāng yì míng hùshi.","vi":"Cô ấy muốn làm y tá.","native_reviewed":false},"v_hsk25_1408":{"zh":"这就是我一直在找的钥匙。","pinyin":"Zhè jiùshì wǒ yìzhí zài zhǎo de yàoshi.","vi":"Đây chính là chiếc chìa khóa tôi vẫn đang tìm.","native_reviewed":false},"v_hsk25_1713":{"zh":"请把所有的窗户都关上。","pinyin":"Qǐng bǎ suǒyǒu de chuānghu dōu guānshàng.","vi":"Hãy đóng tất cả các cửa sổ lại.","native_reviewed":false},"v_hsk25_1861":{"zh":"他没回消息，也许正在开会。","pinyin":"Tā méi huí xiāoxi, yěxǔ zhèngzài kāihuì.","vi":"Anh ấy chưa trả lời tin nhắn, có lẽ đang họp.","native_reviewed":false},"v_hsk25_1356":{"zh":"会议将于明天上午开始。","pinyin":"Huìyì jiāng yú míngtiān shàngwǔ kāishǐ.","vi":"Cuộc họp sẽ bắt đầu vào sáng mai.","native_reviewed":false},"v_hsk25_1047":{"zh":"这条路比较远，不过很安静。","pinyin":"Zhè tiáo lù bǐjiào yuǎn, búguò hěn ānjìng.","vi":"Con đường này khá xa, nhưng rất yên tĩnh.","native_reviewed":false},"v_hsk25_1865":{"zh":"出发前，我把一切都准备好了。","pinyin":"Chūfā qián, wǒ bǎ yíqiè dōu zhǔnbèi hǎo le.","vi":"Trước khi xuất phát, tôi đã chuẩn bị xong mọi thứ.","native_reviewed":false},"v_hsk25_1019":{"zh":"抱歉，我今天不能来参加聚会。","pinyin":"Bàoqiàn, wǒ jīntiān bù néng lái cānjiā jùhuì.","vi":"Xin lỗi, hôm nay tôi không thể đến dự buổi gặp mặt.","native_reviewed":false},"v_hsk25_1227":{"zh":"刚进房间，我就感觉有点儿冷。","pinyin":"Gāng jìn fángjiān, wǒ jiù gǎnjué yǒudiǎnr lěng.","vi":"Vừa vào phòng, tôi đã cảm thấy hơi lạnh.","native_reviewed":false},"v_hsk25_1039":{"zh":"我并没有忘记你的生日。","pinyin":"Wǒ bìng méiyǒu wàngjì nǐ de shēngrì.","vi":"Tôi hoàn toàn không quên sinh nhật của bạn.","native_reviewed":false},"v_hsk25_1435":{"zh":"她这么努力，肯定能完成任务。","pinyin":"Tā zhème nǔlì, kěndìng néng wánchéng rènwu.","vi":"Cô ấy cố gắng như vậy, chắc chắn có thể hoàn thành nhiệm vụ.","native_reviewed":false},"v_hsk25_1013":{"zh":"你的新主意真棒！","pinyin":"Nǐ de xīn zhǔyi zhēn bàng!","vi":"Ý tưởng mới của bạn thật tuyệt!","native_reviewed":false},"v_hsk25_1161":{"zh":"秋天到了，树叶开始掉了。","pinyin":"Qiūtiān dào le, shùyè kāishǐ diào le.","vi":"Mùa thu đến rồi, lá cây bắt đầu rụng.","native_reviewed":false},"v_hsk25_1938":{"zh":"跑步是我最喜欢的运动之一。","pinyin":"Pǎobù shì wǒ zuì xǐhuan de yùndòng zhī yī.","vi":"Chạy bộ là một trong những môn thể thao tôi thích nhất.","native_reviewed":false},"v_hsk25_1959":{"zh":"妈妈在阳台上种了几棵菜。","pinyin":"Māma zài yángtái shàng zhòng le jǐ kē cài.","vi":"Mẹ đã trồng vài cây rau trên ban công.","native_reviewed":false},"v_hsk25_1943":{"zh":"睡觉之前，我会复习生词。","pinyin":"Shuìjiào zhīqián, wǒ huì fùxí shēngcí.","vi":"Trước khi đi ngủ, tôi sẽ ôn từ mới.","native_reviewed":false},"v_hsk25_1613":{"zh":"有任何问题，都可以问我。","pinyin":"Yǒu rènhé wèntí, dōu kěyǐ wèn wǒ.","vi":"Có bất kỳ vấn đề nào cũng có thể hỏi tôi.","native_reviewed":false},"v_hsk25_1897":{"zh":"我想与同事一起解决这个问题。","pinyin":"Wǒ xiǎng yǔ tóngshì yìqǐ jiějué zhège wèntí.","vi":"Tôi muốn cùng đồng nghiệp giải quyết vấn đề này.","native_reviewed":false},"v_hsk25_1538":{"zh":"别把桌子弄脏了。","pinyin":"Bié bǎ zhuōzi nòngzāng le.","vi":"Đừng làm bẩn bàn.","native_reviewed":false},"v_hsk25_1606":{"zh":"我等了半个小时，他却没来。","pinyin":"Wǒ děng le bàn ge xiǎoshí, tā què méi lái.","vi":"Tôi đợi nửa tiếng, vậy mà anh ấy không đến.","native_reviewed":false},"v_hsk25_1708":{"zh":"你帮了我，这就算是我的礼物吧。","pinyin":"Nǐ bāng le wǒ, zhè jiù suàn shì wǒ de lǐwù ba.","vi":"Bạn đã giúp tôi; cứ coi đây là món quà của tôi nhé.","native_reviewed":false},"v_jixu_01":{"zh":"如果今天没做完，明天可以继续。","pinyin":"Rúguǒ jīntiān méi zuòwán, míngtiān kěyǐ jìxù.","vi":"Nếu hôm nay làm chưa xong, ngày mai có thể tiếp tục.","native_reviewed":false},"v_hsk25_1260":{"zh":"时间还够，我们慢慢走吧。","pinyin":"Shíjiān hái gòu, wǒmen mànmàn zǒu ba.","vi":"Thời gian vẫn đủ, chúng ta cứ đi từ từ nhé.","native_reviewed":false},"v_hsk25_1212":{"zh":"父亲每天下班后都会做饭。","pinyin":"Fùqīn měitiān xiàbān hòu dōu huì zuòfàn.","vi":"Bố tôi ngày nào tan làm cũng nấu cơm.","native_reviewed":false},"v_hsk25_1762":{"zh":"这两个答案完全一样。","pinyin":"Zhè liǎng ge dá'àn wánquán yíyàng.","vi":"Hai đáp án này hoàn toàn giống nhau.","native_reviewed":false},"v_hsk25_1719":{"zh":"下课后，我们谈谈学习方法吧。","pinyin":"Xiàkè hòu, wǒmen tántan xuéxí fāngfǎ ba.","vi":"Sau giờ học, chúng ta bàn về phương pháp học nhé.","native_reviewed":false},"v_hsk25_1311":{"zh":"没有水，这些植物很难活下去。","pinyin":"Méiyǒu shuǐ, zhèxiē zhíwù hěn nán huóxiàqù.","vi":"Không có nước, những cây này rất khó sống tiếp.","native_reviewed":false},"v_hsk25_1926":{"zh":"这本书受到了很多读者的欢迎。","pinyin":"Zhè běn shū shòudào le hěn duō dúzhě de huānyíng.","vi":"Cuốn sách này được nhiều độc giả đón nhận.","native_reviewed":false},"v_hsk25_1400":{"zh":"找不到路时，你可以向警察问路。","pinyin":"Zhǎo bu dào lù shí, nǐ kěyǐ xiàng jǐngchá wènlù.","vi":"Khi không tìm được đường, bạn có thể hỏi đường cảnh sát.","native_reviewed":false},"v_hsk25_1941":{"zh":"吃完晚饭之后，我去散步了。","pinyin":"Chīwán wǎnfàn zhīhòu, wǒ qù sànbù le.","vi":"Sau khi ăn tối xong, tôi đã đi dạo.","native_reviewed":false},"v_hsk25_1073":{"zh":"昨晚下了一场大雨。","pinyin":"Zuówǎn xià le yì chǎng dàyǔ.","vi":"Tối qua có một trận mưa lớn.","native_reviewed":false},"v_qingkuang_01":{"zh":"如果情况有变化，请及时告诉我。","pinyin":"Rúguǒ qíngkuàng yǒu biànhuà, qǐng jíshí gàosu wǒ.","vi":"Nếu tình hình thay đổi, hãy báo cho tôi kịp thời.","native_reviewed":false},"v_hsk25_1203":{"zh":"我想要一份米饭和一杯茶。","pinyin":"Wǒ xiǎng yào yí fèn mǐfàn hé yì bēi chá.","vi":"Tôi muốn một suất cơm và một cốc trà.","native_reviewed":false},"v_hsk25_1141":{"zh":"这个问题到底该怎么解决？","pinyin":"Zhège wèntí dàodǐ gāi zěnme jiějué?","vi":"Rốt cuộc nên giải quyết vấn đề này như thế nào?","native_reviewed":false},"v_hsk25_1082":{"zh":"她希望将来成为一名老师。","pinyin":"Tā xīwàng jiānglái chéngwéi yì míng lǎoshī.","vi":"Cô ấy hy vọng sau này trở thành giáo viên.","native_reviewed":false},"v_hsk25_1878":{"zh":"我会永远记得你的帮助。","pinyin":"Wǒ huì yǒngyuǎn jìde nǐ de bāngzhù.","vi":"Tôi sẽ mãi nhớ sự giúp đỡ của bạn.","native_reviewed":false},"v_hsk25_1482":{"zh":"下雨了，你先留在这里吧。","pinyin":"Xiàyǔ le, nǐ xiān liú zài zhèlǐ ba.","vi":"Trời mưa rồi, bạn cứ ở lại đây trước nhé.","native_reviewed":false},"v_jihua_01":{"zh":"周末的计划已经改了。","pinyin":"Zhōumò de jìhuà yǐjīng gǎi le.","vi":"Kế hoạch cuối tuần đã thay đổi.","native_reviewed":false},"v_hsk25_1468":{"zh":"咱俩明天一起去图书馆吧。","pinyin":"Zánliǎ míngtiān yìqǐ qù túshūguǎn ba.","vi":"Hai chúng ta ngày mai cùng đi thư viện nhé.","native_reviewed":false},"v_hsk25_1739":{"zh":"音乐突然停了。","pinyin":"Yīnyuè tūrán tíng le.","vi":"Âm nhạc đột nhiên dừng lại.","native_reviewed":false},"v_hsk25_1480":{"zh":"这家店关门了，我们另找一家吧。","pinyin":"Zhè jiā diàn guānmén le, wǒmen lìng zhǎo yì jiā ba.","vi":"Cửa hàng này đóng cửa rồi, chúng ta tìm một cửa hàng khác nhé.","native_reviewed":false},"v_hsk25_1819":{"zh":"听了这句话，我心里很高兴。","pinyin":"Tīng le zhè jù huà, wǒ xīnli hěn gāoxìng.","vi":"Nghe câu nói này, trong lòng tôi rất vui.","native_reviewed":false},"v_hsk25_1233":{"zh":"感谢你抽时间来看我。","pinyin":"Gǎnxiè nǐ chōu shíjiān lái kàn wǒ.","vi":"Cảm ơn bạn đã dành thời gian đến thăm tôi.","native_reviewed":false},"v_hsk25_1164":{"zh":"我们把见面地点定在车站吧。","pinyin":"Wǒmen bǎ jiànmiàn dìdiǎn dìng zài chēzhàn ba.","vi":"Chúng ta xác định địa điểm gặp nhau ở nhà ga nhé.","native_reviewed":false},"v_hsk25_1272":{"zh":"这个房间由谁来管？","pinyin":"Zhège fángjiān yóu shéi lái guǎn?","vi":"Ai sẽ phụ trách căn phòng này?","native_reviewed":false},"v_hsk25_1223":{"zh":"现在我敢用汉语问路了。","pinyin":"Xiànzài wǒ gǎn yòng Hànyǔ wènlù le.","vi":"Bây giờ tôi đã dám dùng tiếng Trung để hỏi đường.","native_reviewed":false},"v_hsk25_1832":{"zh":"这对兄弟经常一起打篮球。","pinyin":"Zhè duì xiōngdì jīngcháng yìqǐ dǎ lánqiú.","vi":"Hai anh em này thường cùng chơi bóng rổ.","native_reviewed":false},"v_hsk25_1103":{"zh":"我从来没有坐过飞机。","pinyin":"Wǒ cónglái méiyǒu zuòguo fēijī.","vi":"Tôi chưa bao giờ đi máy bay.","native_reviewed":false},"v_hsk25_1874":{"zh":"她第一次参加比赛就赢了。","pinyin":"Tā dì yī cì cānjiā bǐsài jiù yíng le.","vi":"Cô ấy tham gia thi đấu lần đầu đã thắng.","native_reviewed":false},"v_hsk25_1811":{"zh":"有新消息的话，请发给我。","pinyin":"Yǒu xīn xiāoxi de huà, qǐng fā gěi wǒ.","vi":"Nếu có tin mới, hãy gửi cho tôi.","native_reviewed":false},"v_hsk25_1173":{"zh":"我们排成两队，等着进去。","pinyin":"Wǒmen páichéng liǎng duì, děngzhe jìnqù.","vi":"Chúng tôi xếp thành hai hàng, chờ đi vào.","native_reviewed":false}}
function extraExampleBlock(id){const e=extraExamples[id];if(!e)return "";return `<details class="section extra-example"><summary>Ví dụ thêm · tự đối chiếu</summary><p>${zh(escapeHTML(e.zh))}</p><p class="good">${escapeHTML(e.pinyin)}</p><details><summary>Xem nghĩa tiếng Việt</summary><p>${escapeHTML(e.vi)}</p></details><small>AI biên soạn · chưa duyệt bản ngữ · chưa có MP3 riêng.</small></details>`}
const catalog=new Map(HS.words.map(w=>[w.id,w])), pending=new Map(HS.queue.map(w=>[w.id,w])), characters=new Map(HS.chars.map(w=>[w.id,w]))
const known=new Set([...catalog.keys(),...db.grammar.map(w=>w.id)])
const reasons={same_key:'Trùng chữ và âm',no_match:'Chưa khớp âm',multiple_candidates:'Nhiều bản ghi',check_vi:'Cần đối chiếu nghĩa Việt',character_alignment:'Khác số chữ'}
let scope='all',band=4,offset=0,staged=null
const catalogLookupCache=new Map()
const active=w=>w.status==='matched'||aiReady(w.id)||Boolean(state.reviews[w.id])
function effective(w){
 const r=state.reviews[w.id]
 const a=aiPatch(w.id),t=aiExample(w.id),e=a?.example_override,review=HS.v09?.blind?.[w.id],hv=HS.v09?.hanviet?.[w.id],meta=HS.v09?.metadata?.[w.id],tone=HS.v09?.tone?.[w.id]
 const correction=HS.v10?.corrections?.[w.id],fix=HS.v11?.vocab?.example_corrections?.[w.id],tierFix=HS.v11?.vocab?.tier2_corrections?.[w.id]; const ex=correction?{...w.example,...correction}:e?{...w.example,...e}:w.example
 const finalEx={...ex,...(fix?.en?{en:fix.en}:{}),...(fix?.vi?{vi:fix.vi}:{})}
 const translated=fix?.vi||correction?.vi||e?.vi||e?.example_vi||t?.vi
 const n={...w,example:{...finalEx,vi:translated||finalEx.vi||''},ai_review:!!a?.meaning_vi,ai_example:!!translated,example_flags:[...(e?[]:t?.flags||[]),...(review?.status==='needs_review'?[review.notes||'Cần kiểm tra bản dịch ngược']:[])],example_override:!!(e||correction),v10_correction:correction||null,tier2:HS.v10?.tier2?.[w.id]||w.tier2}
 if(fix){n.v11_example_correction=fix;if(fix.vi)n.example_flags=[]}
 if(tierFix)n.tier2={...n.tier2,vn_trap:tierFix.vn_trap,pronunciation_vi:tierFix.pronunciation_vi}
 if(a?.meaning_vi)n.meaning_vi=a.meaning_vi
 if(a?.han_viet)n.han_viet=a.han_viet
 if(hv&&Object.hasOwn(hv,'han_viet'))n.han_viet=hv.han_viet
 n.word_metadata=meta||null;n.tone_data=tone||null;n.blind_review=review||null;n.han_viet_review=hv||null
 if(a?.traditional&&!n.traditional)n.traditional=a.traditional
 return r?{...n,meaning_vi:r.vi,han_viet:r.hv,traditional:r.trad,pinyin:r.py}:n
}
function rebuild(){
 catalogLookupCache.clear()
 for(const old of db.words){
  const v=effective(catalog.get(old.id))
  if(!old.han_viet||state.reviews[old.id])old.han_viet=escapeHTML(v.han_viet||'')
  if(state.reviews[old.id])old.meaning_vi=escapeHTML(v.meaning_vi)
  old.word_metadata=v.word_metadata;old.tone_data=v.tone_data;old.blind_review=v.blind_review;old.v10_correction=v.v10_correction;old.tier2=v.tier2||old.tier2;old.pinyin_clean=v.pinyin_clean
  // Keep original 17 curated workplace cards unchanged unless the learner explicitly revises them.
 }
 for(const c of db.chars){
  const n=characters.get(c.id)
  if(n?.han_viet.length){c.han_viet=n.han_viet;c.audit.review_note='Âm tham khảo từ nguồn mở.'}
 }
 db.extended=HS.words.filter(w=>active(w)&&!w.tier2).map(w=>{
  const n=effective(w)
  const x={...n,extra:true,meaning_vi:escapeHTML(n.meaning_vi),pinyin:escapeHTML(n.pinyin),han_viet:escapeHTML(n.han_viet||''),traditional:escapeHTML(n.traditional||''),pos:[],tier2:n.tier2||{vn_trap:null,collocations:[],confusable_ids:[]}}
  lookup[x.id]=x
  db.ex[x.id]=x.example.vi?{listening:{text_zh:x.example.zh,reference_vi:escapeHTML(x.example.vi)},production:{prompt_vi:escapeHTML(x.example.vi),reference_zh:x.example.zh}}:{listening:{text_zh:x.hanzi,reference_vi:x.meaning_vi},production:{prompt_vi:x.meaning_vi,reference_zh:x.hanzi}}
  return x
 })
 all=[...db.words,...db.grammar,...db.extended]
 db.core=all.filter(w=>w.hanzi&&Engine.isCore(w));db.foundation=all.filter(w=>w.hanzi&&!Engine.isCore(w))
 // Interleave one grammar lesson after five prioritized vocabulary entries.
 // Learner opt-ins and due reviews retain their pre-existing priority.
 const rank=w=>w.tier1?.subtlex_rank??1e9
 const sourceOrder=HS.words.filter(w=>Engine.isCore(w)&&active(w)).map(w=>lookup[w.id]).sort((a,b)=>rank(a)-rank(b))
 db.grammarCore=db.grammar.filter(Engine.isCore);db.grammarFoundation=db.grammar.filter(g=>!Engine.isCore(g))
 const grammar=db.grammarCore,order=[]
 let gi=0;sourceOrder.forEach((w,i)=>{order.push(w);if((i+1)%5===0&&gi<grammar.length)order.push(grammar[gi++])})
 order.push(...grammar.slice(gi));order.forEach((w,i)=>w.simOrder=i)
 if(typeof Course!=="undefined")Course.rank()

}
const needLabels={meaning_vi:'Cách dùng / nghĩa',han_viet:'Âm Hán Việt',blind_examples:'Bản dịch ví dụ',separable:'Ly hợp',tone_lexical:'Thanh điệu từ vựng',tone_context:'Biến điệu theo ngữ cảnh',grammar:'Ngữ pháp',tier2:'Lớp cách dùng'}
function reviewWarnings(w){
 const out=[]
 for(const [category,list] of Object.entries(HS.v10?.needs_review||{})){
  if(!Array.isArray(list)||!needLabels[category])continue
  for(const r of list)if(r.id===w.id){if(category==='blind_examples'&&w.v11_example_correction?.vi)continue;const body=category==='grammar'&&['g_hsk4_2025_p392_13','g_hsk4_2025_p392_20'].includes(w.id)?'V1.1 đã tách thành nhóm nhỏ và thêm bài luyện từng trọng điểm. Cảnh báo nguồn v1.0 về các sắc thái đa nghĩa vẫn cần duyệt độc lập.':r.notes||r.reason||r.vi_suggestion||(category==='tone_context'?'Phụ thuộc môi trường phát âm, chưa khẳng định thanh thực tế.':category==='tone_lexical'?'Còn khác biệt giữa các nguồn; chưa chốt.':'Chưa đủ căn cứ để xác nhận.')
   out.push('<li><strong>'+escapeHTML(needLabels[category])+':</strong> '+escapeHTML(body)+(r.vi_suggestion?' · Gợi ý: '+escapeHTML(r.vi_suggestion):'')+'</li>')}
 }
 if(w.v11_example_correction)out.unshift('<li><strong>Đã hiệu chỉnh AI, chưa duyệt bản ngữ:</strong> '+escapeHTML(w.v11_example_correction.note_vi)+'</li>')
 if(w.v10_correction)out.unshift('<li><strong>'+(w.id==='v_hsk25_1363'||w.id==='v_hsk25_1951'?'Đã sửa câu gượng:':'Đã thay ví dụ lệch cách đọc:')+'</strong> '+escapeHTML(w.v10_correction.note_vi)+'</li>')
 return out.length?'<div class="section warn" role="note"><strong>⚠ '+(w.pattern?'Cảnh báo toàn bài (không phải gợi ý câu đang làm)':'Cần chú ý khi học')+'</strong><ul>'+out.join('')+'</ul></div>':''
}
function tier2Content(w){
 const t=w.tier2
 if(!t||!t.collocations?.length)return ''
 const pairs=t.confusing_pairs||[]
 return '<div class="section"><h3>Cụm từ thường dùng</h3>'+t.collocations.map(c=>'<div class="between"><div>'+zh(escapeHTML(c.zh))+' · '+escapeHTML(c.pinyin)+'<p class="muted">'+escapeHTML(c.vi)+'</p></div>'+sound(c.zh,'tiny')+'</div>').join('')+'</div><div class="section"><h3>Lưu ý khi dịch</h3><p>'+escapeHTML(t.vn_trap||'Chưa ghi nhận bẫy riêng; không dịch từng chữ máy móc.')+'</p>'+(t.han_viet_trap?'<p>'+escapeHTML(t.han_viet_trap)+'</p>':'')+(t.polyphone_vi?'<p><strong>Đa âm:</strong> '+escapeHTML(t.polyphone_vi)+'</p>':'')+(pairs.length?'<h3>Phân biệt</h3>'+pairs.map(c=>'<p>'+zh(escapeHTML(c.target_word))+' · '+escapeHTML(c.distinction_note)+(c.target_id&&catalog.has(c.target_id)?btn(lookup[c.target_id]?'detail':'entry','Xem từ','outline',c.target_id):'')+'</p>').join(''):t.contrast_vi?'<p>'+escapeHTML(t.contrast_vi)+'</p>':'')+'<small>Đối chiếu AI; chưa duyệt bản ngữ.</small></div>'
}
function dataAnnotations(w){
 const m=w.word_metadata,t=w.tone_data
 if(!m&&!t)return reviewWarnings(w)
 const labels={spoken:'thiên khẩu ngữ',written:'thiên văn viết',workplace:'bối cảnh công việc',neutral:'trung tính (tham khảo)'}
 const a=HS.v11?.vocab?.tone_by_id?.[w.id],r=t?.readings?.[0],fmt=x=>Array.isArray(x)?x.map(v=>Array.isArray(v)?v.join('-'):v).join(' / '):'Chưa xác minh'
 const lexical=t?.lexical_tone_pattern??null,dict=a?.dictionary_pattern??r?.dictionary_tone_pattern??null,candidates=a?.dictionary_candidates??r?.dictionary_tone_candidates??[],source=a?.source_pattern??t?.tone_pattern??null
 const toneNote=a?.note_vi||'Biến điệu phụ thuộc môi trường phát âm; chưa xác nhận âm TTS thực tế.'
 const toneHtml='<p>Thanh gốc từ điển (tham chiếu): '+escapeHTML(fmt(dict)+(candidates.length>1?' · các dạng '+fmt(candidates):''))+' · Thanh gốc đã xác định trong dữ liệu: '+escapeHTML(fmt(lexical))+'</p><p>Biến điệu/đọc theo nguồn: '+escapeHTML((a?.source_pinyin||t?.source_pinyin||'')+' · '+fmt(source))+'</p><small>'+escapeHTML(toneNote)+'</small>'
 return `<div class="section"><h3>Ghi chú ngôn ngữ</h3><p>Ly hợp: ${m?.is_separable===true?'Có (AI đối chiếu)':m?.is_separable===false?'Không theo nghĩa này':'Chưa xác minh'} · Ngữ vực: ${escapeHTML(labels[m?.register]||'Chưa xác minh')}</p>${toneHtml}<small>${escapeHTML(m?.separable_note||'')}${w.blind_review?.status?' · Dịch ngược AI: '+(w.v11_example_correction?.vi?'bản dịch đã hiệu chỉnh; kết quả cũ không áp dụng':w.v10_correction?'ví dụ đã thay; kết quả cũ không áp dụng':w.blind_review.status==='semantic_match'?'khớp nghĩa (không xác nhận cách kết hợp từ)':'cần xem lại') :''}</small></div>`+reviewWarnings(w)
}
function hanzii(w){
 if(w.pattern)return ''
 return `<a class="btn lookup" href="https://hanzii.net/search/${w.char?'kanji':'word'}/${encodeURIComponent(w.char||w.hanzi)}?hl=vi" target="_blank" rel="noopener noreferrer">${I('BookOpen')}Tra Hanzii</a>`
}
function sourceInfo(){
 return `<details class="section"><summary>Nguồn và kiểm chứng</summary><p>Đối chiếu chữ, pinyin, cấp và số phân biệt từ đồng hình của <a href="https://github.com/uranbekanarbaev/hsk-3.0-vocabulary-dataset">hsk-tutor.com</a> với <a href="https://www.chinesetest.cn/hsk">HSK 11/2025</a>. Có ${HS.info.stats.different_ids} ID khác số thứ tự trong PDF.</p>
 <p>HSK 3.0 word data: <a href="https://hanzidrill.com/open-data">hsk3-vocabulary by Yujay</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Đã tách câu ví dụ, pinyin và nghĩa Anh.</p>
 <p>Nghĩa Việt từ <a href="https://github.com/ph0ngp/CVDICT">CVDICT của Phong Phan</a>, có sử dụng dịch máy. Từ điển và âm Hán Việt trích lọc, chuẩn hóa theo <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>. ${escapeHTML(HS.info.attribution)}. <a href="https://github.com/OpenCidian/opencidian-data">OpenCidian</a> · <a href="https://github.com/binhbuithithanh/hanzi-sino-vietnamese">Kai Hanzi, CC BY 4.0</a> (âm từng chữ). Phân rã từ Make Me a Hanzi, <a href="licenses/LGPL">LGPL 3+</a>.</p><p>Ngữ pháp: đề cương chính thức 11/2025, <a href="https://download.chinesetest.cn/newhsk-site/Syllabus/H_DG_1110.pdf">HSK 考试大纲</a>; giải thích và ví dụ mới do AI biên soạn tiếng Việt, chưa được giáo viên duyệt. SUBTLEX-CH-WF, Cai & Brysbaert (2010). Tần suất theo mặt chữ. Nút Tra Hanzii chỉ mở trang đối chiếu khi bạn bấm.</p></details>`
}
function inspectChar(id){
 const c=characters.get(id)
 modal('Chi tiết chữ Hán',`<div class="stack"><div class="between">${zh(c.char,'big')}${hanzii(c)}</div>
 <p>${c.pinyin.join(', ')} · HSK ${c.hsk30_level} · ${c.handwrite_required?'Cần viết tay':'Nhận đọc'}</p>
 <p>Hán Việt · ${c.han_viet.join(', ')||'Chưa xác minh'}</p>
 <p>Bộ thủ · ${c.radical||'—'} · ${c.strokes||'—'} nét<br>Phân rã · ${c.ids||'Chưa có'}</p>
 ${c.confusing_lookalikes?.length?'<h3>Chữ dễ nhìn nhầm</h3>'+c.confusing_lookalikes.map(x=>'<p>'+btn('hz',zh(escapeHTML(x.target_char)),'outline',x.target_id)+' '+escapeHTML(x.distinction_note)+'</p>').join(''):''}
 <small>${c.audit.han_viet.source.join(' · ')||'Chưa có nguồn phù hợp'}. ${c.audit.han_viet.verified?'Hai nguồn có âm trùng nhau.':'Chưa xác nhận chéo.'}</small></div>`)
}
// Lookup accepts spaced/joined pinyin and tone numbers only where source syllables/tones exist.
const compactPinyin=s=>String(s||'').normalize('NFKC').toLowerCase().normalize('NFD').replace(/u\u0308/gu,'v').replace(/\p{M}/gu,'').replace(/[\s'’\-]/gu,'')
const markedPinyin=s=>String(s||'').normalize('NFKC').toLowerCase().replace(/[\s'’\-]/gu,'')
function numericPinyinKeys(w,x){
 const tone=HS.v09?.tone?.[w.id],out=new Set();
 for(const r of tone?.readings||[]){const sy=r.syllables||[],ts=r.source_tone_pattern||[];if(sy.length&&sy.length===ts.length&&ts.every(n=>Number.isInteger(n)&&n>=0&&n<=5))out.add(sy.map((v,i)=>compactPinyin(v)+(ts[i]===0?5:ts[i])).join(''))}
 // A one-character reading with a written tone mark is safely one syllable.
 if([...(x.hanzi||x.char||'')].length===1){for(const reading of [x.pinyin,x.normalized_pinyin].flat().filter(Boolean)){const mark=String(reading).normalize('NFD').match(/[\u0304\u0301\u030c\u0300]/u)?.[0],number={'\u0304':1,'\u0301':2,'\u030c':3,'\u0300':4}[mark],base=compactPinyin(reading);if(number&&/^[a-zv]+$/.test(base))out.add(base+number)}}
 return [...out]
}
function makeLookupQuery(query){const compact=compactPinyin(query);return {raw:query.trim(),needle:norm(query),compact,marked:markedPinyin(query),numeric:/^(?:[a-zv]+[0-5])+$/u.test(compact),nq:compact.replaceAll('0','5'),pyQuery:/^[a-zv]+$/.test(compact)}}
function lookupCacheEntry(w,isChar){
 const key=(isChar?'char:':'word:')+w.id,review=isChar?null:state.reviews[w.id]||null,cached=catalogLookupCache.get(key);if(cached&&cached.review===review)return cached
 const x=isChar?w:effective(w),py=[x.pinyin,x.pinyin_clean,x.normalized_pinyin].flat().filter(Boolean)
 const entry={review,hanzi:x.hanzi||x.char,marked:py.map(markedPinyin),compact:py.map(compactPinyin),numeric:numericPinyinKeys(w,x),generic:norm([x.entry,x.hanzi,x.char,x.pinyin,x.pinyin_clean,x.han_viet,x.meaning_vi,x.gloss_en,x.id].join(' '))}
 catalogLookupCache.set(key,entry);return entry
}
function lookupScore(x,q){
 if(!q.needle)return 1
 if(q.numeric)return x.numeric.includes(q.nq)?5:x.numeric.some(k=>k.startsWith(q.nq))?2:0
 if(x.hanzi===q.raw)return 6
 if(q.pyQuery&&x.marked.includes(q.marked))return 5
 if(q.pyQuery&&x.compact.includes(q.compact))return 4
 if(x.generic.includes(q.needle))return 2
 return q.pyQuery&&x.compact.some(v=>v.startsWith(q.compact))?1:0
}
const compactGrammar=s=>norm(s).replace(/[\s…⋯.，,。\/；;:：]/gu,'')
function grammarList(){
 const needle=norm(kq),compact=compactGrammar(kq);const data=db.grammar.filter(g=>(!band||g.hsk30_level===band)&&(!needle||norm([g.pattern,g.name_vi,g.tier2?.formula,g.tier2?.when_to_use].join(' ')).includes(needle)||(compact&&compactGrammar(g.pattern).includes(compact))))
 if(needle)data.sort((a,b)=>Number(compactGrammar(b.pattern)===compact)-Number(compactGrammar(a.pattern)===compact))
 return '<small>'+data.length+' mục ngữ pháp</small><div class="grid">'+(data.map(g=>btn('detail',zh(g.pattern)+escapeHTML(g.name_vi),'panel',g.id)).join('')||'<p>Không có mục phù hợp.</p>')+'</div>'
}
function bookList(){
 const isChar=scope==='char',list=isChar?HS.chars:HS.words,query=makeLookupQuery(kq),needle=query.needle,scores=new Map()
 const data=list.filter(w=>{
  if(band&&band!==w.hsk30_level)return false
  if(!isChar){
   if(scope==='pending'&&active(w))return false
   if(scope==='ready'&&!active(w))return false
   if(scope==='reviewed'&&!state.reviews[w.id])return false
  }
  if(!needle)return true
  const score=lookupScore(lookupCacheEntry(w,isChar),query);scores.set(w.id,score);return score>0
 })
 if(needle)data.sort((a,b)=>scores.get(b.id)-scores.get(a.id))
 if(offset>=data.length)offset=Math.max(0,Math.floor((data.length-1)/18)*18)
 const a=data.slice(offset,offset+18)
 return `<div class="between"><small>${data.length?offset+1:0}–${offset+a.length} / ${data.length} mục</small><div class="row">${offset?btn('page',I('ChevronLeft'),'round',-18,'Trang trước'):''}${offset+18<data.length?btn('page',I('ChevronRight'),'round',18,'Trang tiếp theo'):''}</div></div><div class="grid vocabulary">${a.map(w=>{
 const item=isChar?w:effective(w),held=!isChar&&!active(w)
 const label=isChar?(w.han_viet.join(', ')||'Thiếu âm Hán Việt'):held?pending.get(w.id).reasons.map(r=>reasons[r]).join(' · '):displayMeaning(item.meaning_vi)
 return btn(isChar?'hz':'entry',`<div class="between">${zh(w.entry||w.char)}<span class="count">HSK ${w.hsk30_level}</span></div><span class="good">${escapeHTML(isChar?w.pinyin.join(', '):item.pinyin)}</span><span class="clamp ${held?'warn':'muted'}">${escapeHTML(label)}</span>${!isChar&&state.reviews[w.id]?'<small>Đã duyệt trên máy</small>':''}`,'panel',w.id)
 }).join('')||'<p>Không có mục phù hợp.</p>'}</div>`
}
function library(){
 const cohort=HS.words.filter(w=>!band||w.hsk30_level===band)
 const catalogTabs=[['all','Từ vựng · '+cohort.length],['char','Chữ Hán'],['grammar','Ngữ pháp']]
 return `<div class="stack">
 <div class="filters row wraprow">${catalogTabs.map(([k,name])=>btn('filter',name,scope===k?'primary':'outline',k)).join('')}</div>
 <div class="filters"><label>Phạm vi <select id="band" aria-label="Lọc theo cấp">${opts([[4,'HSK 4 · Trọng tâm'],[0,'Tất cả cấp · Tra cứu'],...[1,2,3].map(n=>[n,'HSK '+n+' · Nền'])],band)}</select></label></div>
 <div class="filters">${search('catalogSearch',scope==='grammar'?'Tìm cấu trúc hoặc nghĩa…':'Tìm chữ, pinyin (gong4tong2) hoặc nghĩa…',kq)}</div>
 <section id="bookList" class="stack">${scope==='grammar'?grammarList():bookList()}</section>
 </div>`
}

// CVDICT sometimes embeds classifier references between two useful senses.
const classifierForm=String.raw`\p{Script=Han}+(?:\|\p{Script=Han}+|\[\p{Script=Han}+\])?\s*(?:\[[\p{L}\d\s:'ü]+\]|\([\p{L}\d\s:'ü]+\))`
const classifierList=new RegExp(String.raw`\bLT\s*[:：]\s*${classifierForm}(?:\s*[,，]\s*${classifierForm})*`,'gu')
// Render only: preserve original dictionary values and all alternate readings.
function markedReading(sy,n){
 sy=sy.replace(/u:/gi,c=>c[0]==='U'?'Ü':'ü').replace(/v/gi,c=>c==='V'?'Ü':'ü');const low=sy.toLowerCase(),vowels='aeiouü',marks=['','\u0304','\u0301','\u030c','\u0300',''];let i=low.indexOf('a');if(i<0)i=low.indexOf('e');if(i<0)i=low.indexOf('ou');if(i<0){for(let j=low.length-1;j>=0;j--)if(vowels.includes(low[j])){i=j;break}}return i<0?sy:(sy.slice(0,i)+sy[i]+marks[Number(n)]+sy.slice(i+1)).normalize('NFC')
}
function displayMeaning(text){
 if(!text)return ''
 let cleaned=text.replace(classifierList,'').replace(/\bLT\s*[:：]/g,'Lượng từ:')
 // Bracketed pinyin can consist of joined syllables (hui2lai5) or spaced syllables.
 cleaned=cleaned.replace(/\[((?:[a-züv:]+[1-5](?:[\s'’\-]*))+)\]/giu,(_,py)=>' ('+[...py.matchAll(/([a-züv:]+)([1-5])/giu)].map(m=>markedReading(m[1],m[2])).join(' ')+')')
 cleaned=cleaned.replace(/(\p{Script=Han}+)\|(\p{Script=Han}+)/gu,'$1 / $2').replace(/\)\s*\/\s*\(/g,') / (')
 if(cleaned===text)return text
 return cleaned.replace(/\(\s*\)/g,'').split('·').map(s=>s.trim()).filter(Boolean).join(' · ')
}
const quickPosNames={
 名:'Danh từ',动:'Động từ',形:'Tính từ',副:'Phó từ',代:'Đại từ',连:'Liên từ',助:'Trợ từ',
 介:'Giới từ',量:'Lượng từ',数:'Số từ',叹:'Thán từ',前缀:'Tiền tố',后缀:'Hậu tố'
}
function quickLookup(token,line){
 const src=catalog.get(token.v_id)
 const word=src&&effective(src)
 const text=token.t||word?.hanzi
 if(!text)return
 const py=token.p||word?.pinyin
 const vi=displayMeaning(word?.meaning_vi)||(hasCourse&&Course.glossFor(text))
 const kinds=word?.part_of_speech?.split('、').filter(Boolean)||[]
 const sourceLine=line?.vi?line:(!word?.example?.vi&&src?HS.contexts.find(p=>p.items.some(l=>l.tokens.some(t=>t.v_id===src.id)))?.items.find(l=>l.tokens.some(t=>t.v_id===src.id)):null)
 const ex=sourceLine?{zh:sourceLine.zh,pinyin:sourceLine.tokens.map(t=>t.p||t.t).join(' ').replace(/\s+([，。！？、；：])/gu,'$1'),vi:sourceLine.vi}:word?.example
 const listen=word&&lookup[src.id]?wordSound(word,text):sound(text)
 const canEnroll=src&&active(src)&&lookup[src.id]&&db.ex[src.id]&&!Engine.isCore(lookup[src.id]);const opted=canEnroll&&Engine.isOpted(state,src.id);const eligible=canEnroll&&!opted
 modal('Tra nhanh',`<div class="quick-lookup stack">
  <div class="quick-head between">${zh(escapeHTML(text),'big')}${listen}</div>
  ${py?`<p class="pinyin">${escapeHTML(py)}</p>`:''}
  <div class="row wraprow quick-chips">${kinds.map(k=>`<span class="quick-pos">${escapeHTML(quickPosNames[k]||k)}</span>`).join('')}${word?.han_viet?`<span class="quick-hv quick-pos">Hán Việt · ${escapeHTML(word.han_viet)}</span>`:''}</div>
  <div><small>Nghĩa tiếng Việt</small><p class="quick-meaning">${escapeHTML(vi||'Nghĩa Việt cần đối chiếu.')}</p></div>
  ${ex?.zh?`<div class="quick-example"><small>Ví dụ trong ngữ cảnh</small><div class="between">${zh(escapeHTML(ex.zh))}${sound(ex.zh,'tiny')}</div>
    ${ex.pinyin?`<p class="turn-pinyin">${escapeHTML(ex.pinyin.replace(/\s+([，。！？、；：])/gu,'$1'))}</p>`:''}
    <p>${escapeHTML(ex.vi||'Chưa có bản dịch tiếng Việt đã lưu.')}</p></div>`:''}
  ${src?(window.HanziD02?.lookupPanel(src.id)||'')+extraExampleBlock(src.id)+`<div class="quick-actions" aria-live="polite">${btn('entry-full','Xem chi tiết','outline',src.id)}${eligible?btn('enroll','Thêm vào ôn','primary',src.id):opted?'<button class="outline state-correct" disabled>✓ Đã thêm vào ôn</button>':''}</div>`:
    '<small>Nghĩa theo ngữ cảnh của bài.</small>'}
 </div>`)
}
function entry(id){
 const src=catalog.get(id),n=effective(src),prob=pending.get(id),r=state.reviews[id],e=n.example
 const candidates=prob?.candidates||[],ai=aiPatch(id)
 const ctext=c=>`${c.traditional} · ${c.pinyin} · ${c.vi.map(displayMeaning).filter(Boolean).join(' / ')||c.en.join(' / ')}`
 modal(`HSK ${n.hsk30_level} · ID ${n.source_id}`,`<div class="stack entry">
 <div class="between">${zh(n.entry,'big')}${HS.v11?.vocab?.audio_by_id?.[n.id]?wordSound(n):''}${hanzii(n)}</div>
 <div><strong class="good">${escapeHTML(n.pinyin)}</strong> · ${n.part_of_speech||'—'} · ${escapeHTML(n.traditional||'—')}<p>${escapeHTML(displayMeaning(n.meaning_vi)||'Chưa chọn nghĩa Việt')}</p><small>Hán Việt · ${escapeHTML(n.han_viet||'Chưa xác minh')}${!n.han_viet&&(n.han_viet_review?.han_viet_suggestion||ai?.han_viet_suggestion)?' · Gợi ý chưa xác minh: '+escapeHTML(n.han_viet_review?.han_viet_suggestion||ai.han_viet_suggestion):''}</small></div>
 <div class="bubble"><p>${zh(escapeHTML(e.zh))}</p><p class="good">${escapeHTML(e.pinyin)}</p><p>${escapeHTML(e.vi||'Chưa có bản dịch tiếng Việt')}</p>${e.vi?'<small>'+(n.v11_example_correction?.vi?'Bản dịch đã hiệu chỉnh AI':n.example_override?'Ví dụ thay thế do AI biên soạn':'Bản dịch AI')+' · chưa duyệt độc lập</small>':'<small>'+escapeHTML(e.en)+'</small>'}</div>
 ${window.HanziD02?.lookupPanel(id)||''}
 ${active(src)?`<div class="row">${btn('learn',Engine.isCore(n)?'Học thẻ này':'Tra cứu / tự luyện','primary',id)}${!Engine.isCore(n)&&!Engine.isOpted(state,id)?btn('enroll','Thêm vào ôn','outline',id):''}${btn('mark',I('Bookmark')+(state.saved.includes(id)?'Đã lưu':'Lưu thẻ'),'outline',id)}</div>`:''}
  ${extraExampleBlock(n.id)}
  ${tier2Content(n)}${dataAnnotations(n)}
 <p class="muted">${r?'Đã duyệt trên thiết bị này.':aiReady(id)?'Đã biên soạn nghĩa theo ngữ cảnh bằng AI, chưa có xác nhận độc lập.':prob?prob.reasons.map(k=>reasons[k]).join(' · '):'Nghĩa tự động từ CVDICT, chưa duyệt thủ công.'}</p>
  ${n.example_flags.length?'<p class="warn">Câu gốc cần chú ý: '+escapeHTML(n.example_flags.join('; '))+'</p>':''}
 <details ${prob&&!r?'open':''}><summary>Đối chiếu và chốt cách dùng</summary><div class="stack section">
 <p>Nghĩa Anh theo HSK · ${escapeHTML(n.gloss_en)}</p>${ai?.notes?'<p>Ghi chú AI: '+escapeHTML(ai.notes)+'</p>':''}${ai?.meaning_vi_original?'<details><summary>Nghĩa từ nguồn gốc (chưa rút gọn)</summary><p>'+escapeHTML(displayMeaning(ai.meaning_vi_original))+'</p></details>':''}
 ${candidates.map((c,i)=>btn('pick',escapeHTML(ctext(c)),'outline choice',id+':'+i)).join('')}
 ${prob?.other_readings?.length?'<small>Cách đọc khác để tham khảo, không tự ghép</small>'+prob.other_readings.map(c=>`<p>${escapeHTML(ctext(c))}</p>`).join(''):''}
 <label>Cách đọc HSK<select id="rpy">${opts(n.normalized_pinyin.map(py=>[escapeHTML(py),escapeHTML(py)]),escapeHTML(r?.py||n.normalized_pinyin[0]))}</select></label>
 <label>Nghĩa tiếng Việt<textarea id="rvi" maxlength="1000" rows="3">${escapeHTML(n.meaning_vi||'')}</textarea></label>
 <label>Âm Hán Việt (tùy chọn)<input id="rhv" maxlength="120" value="${escapeHTML(n.han_viet||'')}"></label>
 <label>Phồn thể<input id="rtrad" maxlength="40" value="${escapeHTML(n.traditional||'')}"></label>
 <input type="hidden" id="candidate" value="${r?.choice??-1}">
 <small id="reviewNote">Chỉ lưu sau khi đối chiếu. Bản gốc được giữ nguyên.</small>
 ${btn('resolve','Xác nhận nghĩa và lưu','primary',id)}
 </div></details>
 <details><summary>Kiểm chứng theo trường</summary>
 <p>Số mục PDF ${src.hsk_number} · Trang ${src.hsk_page} · ${src.drill_id}</p>
 <p>Pinyin · ${src.audit.pinyin.verified?'Khớp ít nhất một cách đọc từ điển':'Chưa khớp'}</p>
 <p>Hán Việt · ${r?'Bản ghi cục bộ':src.audit.han_viet.verified?'Đã đối chiếu âm từng chữ':'Cần kiểm tra theo ngữ cảnh'}</p>
 <p>Nghĩa Việt · ${r?'Đã duyệt cục bộ':aiReady(id)||n.ai_review?'AI đối chiếu, chưa duyệt độc lập':'Chưa duyệt'}</p><p>Ngữ pháp và bản ngữ · Chưa duyệt</p>${ai?.source_candidate?'<small>Tham khảo dòng CC-CEDICT '+escapeHTML(ai.source_candidate.cc_line??'—')+' · '+escapeHTML(ai.source_candidate.pinyin??'')+'</small>':''}
 <p>Hạng SUBTLEX-CH · ${n.tier1.subtlex_rank??'Chưa có'}</p>
 <div class="row wraprow">${n.hanzi_ids.map(k=>btn('hz',zh(characters.get(k).char),'outline',k)).join('')}</div></details>
 </div>`)
}
function selectCandidate(v){
 const [id,i]=v.split(':'),c=pending.get(id).candidates[Number(i)]
 $('#rpy').value=c.pinyin
 $('#rvi').value=c.vi.join(' · ').slice(0,1000)
 $('#rhv').value=c.han_viet||''
 $('#rtrad').value=c.traditional
 $('#candidate').value=i
 $('#reviewNote').textContent='Đã chọn bản ghi '+(Number(i)+1)+'. Hãy kiểm tra nghĩa Việt trước khi lưu.'
}
function resolveEntry(id){
 const vi=$('#rvi').value.trim()
 if(!catalog.get(id).normalized_pinyin.includes($('#rpy').value)){$('#reviewNote').textContent='Hãy chọn cách đọc HSK hợp lệ.';return}
 if(!vi||vi.length>1000){$('#reviewNote').textContent='Hãy điền nghĩa phù hợp với ví dụ, tối đa 1.000 ký tự.';$('#rvi').focus();return}
 const change={vi,hv:$('#rhv').value.trim(),trad:$('#rtrad').value.trim(),py:$('#rpy').value,choice:Number($('#candidate').value),at:Date.now()}
 const prior=state.reviews[id]
 state.reviews[id]=change
 if(!save()){if(prior)state.reviews[id]=prior;else delete state.reviews[id];$('#reviewNote').textContent='Không lưu được. Hãy sao lưu hồ sơ.';return}
 dlg.close();rebuild();render();toast('Đã lưu quyết định trên thiết bị này.')
}
