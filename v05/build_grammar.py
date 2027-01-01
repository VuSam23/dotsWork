import json, pathlib, copy, hashlib
from jsonschema import Draft202012Validator
D=pathlib.Path(__file__).resolve().parent
I=D
S='https://download.chinesetest.cn/newhsk-site/Syllabus/H_DG_1110.pdf'
lesson=D/'../dist/lesson.js'
base=json.loads((I/'grammar-v04.json').read_text())
original_db=json.JSONDecoder().raw_decode(lesson.read_text().split('=',1)[1])[0]
data=copy.deepcopy(base)
ex={g['id']:copy.deepcopy(original_db['ex'][g['id']]) for g in base}
crosswalk=[]
def absolute_page(p): return p+3
def source(p):return f'{S}#page={absolute_page(p)}'
group_names={
392:['词类 / 能愿动词','词类 / 指示代词','词类 / 专用名量词','词类 / 借用名量词','词类 / 动量词','词类 / 程度副词','词类 / 范围副词','词类 / 时间副词','词类 / 频率副词','词类 / 方式副词','词类 / 关联副词','词类 / 情态副词','词类 / 语气副词','词类 / 时间处所介词','词类 / 施事受事介词','词类 / 原因介词','词类 / 对象介词','词类 / 凭借依据介词','词类 / 连接词或词组','词类 / 连接分句或句子','词类 / 其他助词','词类 / 叹词','短语 / 结构类型','短语 / 四字格','短语 / 四字格','短语 / 四字格','短语 / 固定短语','短语 / 固定短语','短语 / 固定短语','短语 / 固定短语','短语 / 固定短语'],
393:['固定格式']*18+['句子成分 / 程度补语2','句子成分 / 可能补语2','句类 / 反问句2','句类 / 反问句2']+['特殊句型 / 把字句2']*4+['特殊句型 / 被动句2']+['特殊句型 / 兼语句2']*3,
394:['特殊句型 / 比较句3']*2+['特殊句型 / 双重否定句']+['复句 / 并列复句']*3+['复句 / 承接复句']*3+['复句 / 递进复句']*4+['复句 / 选择复句']+['复句 / 转折复句']*4+['复句 / 假设复句']*3+['复句 / 条件复句']*2+['复句 / 因果复句']*2+['复句 / 目的复句']+['复句 / 让步复句']+['复句 / 紧缩复句']*2+['特殊表达法 / 数的表示法']*3
}
# The printed table places 既然…就… in the 因果复句 section; row label checked directly from PDF layout.
# Page 394 order: 既然 (24), 由于 therefore (25); both in causal group, not conditional.
assert all(len(group_names[p])==len((D/f'grammar_{p}.txt').read_text().splitlines()) for p in group_names)
source_detail={
(392,13):'才4、就5、并1、还4、竟然、究竟、正好、到底、难道、千万、确实、只好、差（一）点儿',
(392,14):'自、当、由1、随着、等1',
(392,15):'将、由2、叫、让',
(392,16):'由于1',
(392,17):'对于、与1',
(392,19):'并2、而1、与2',
(392,20):'此外、而2、既然、甚至、不过、并且、不光、不仅、另外、要是、因此、由于2、加上',
(392,21):'等2、者、之、就是',
(393,19):'程度补语2：形容词/心理动词+死了/厉害',
(393,20):'可能补语2：动词+得/不+了',
(394,30):'概数表示法3：数词+来+量词',
(394,31):'用“大约、左右、前后”表示概数',
(394,32):'小数、分数、百分数、倍数的表示法',
}
group_examples={
(392,2):'Ví dụ ngắn: 各部门都准备好了 (các bộ phận đều đã sẵn sàng); 各位请坐 (mời quý vị ngồi); 各种办法 (đủ loại cách); 任何人都可以参加 (bất kỳ ai cũng được tham gia); 此事 (việc này).',
(392,3):'一打纸杯 (một tá cốc giấy); 一袋米 (một túi gạo); 一棵树 (một cây); 一台电脑 (một máy tính); 一幅画 (một bức tranh).',
(392,4):'一脸汗 (mồ hôi đầy mặt); 一手油 (tay dính đầy dầu); 一盒饼干 (một hộp bánh quy); 一屋子人 (người đầy phòng); 一桌子菜 (một bàn đầy món ăn).',
(392,5):'看一场比赛 (xem một trận đấu); 吃一顿饭 (ăn một bữa); 跑一趟银行 (đi ngân hàng một chuyến).',
(392,6):'十分重要 (rất quan trọng); 更加方便 (càng tiện); 稍等 (đợi một chút); 稍微小一点儿 (nhỏ hơn chút); 尤其喜欢 (đặc biệt thích); 多么漂亮啊 (đẹp biết bao).',
(392,7):'共十位 (tổng mười người); 全到了 (đều đến rồi); 光看不练 (chỉ xem không luyện); 仅三次 (chỉ ba lần); 仅仅五分钟 (chỉ vỏn vẹn năm phút); 至少三天 (ít nhất ba ngày).',
(392,8):'按时完成 (hoàn thành đúng giờ); 从来没迟到过 (chưa từng đến muộn); 赶紧走 (mau đi); 赶快回来 (mau về); 已确认 (đã xác nhận); 忽然停电 (đột nhiên mất điện); 将公布 (sẽ công bố); 将要开始 (sắp bắt đầu); 从不迟到 (chưa bao giờ muộn); 本来很安静 (vốn rất yên).',
(392,9):'重新检查 (kiểm tra lại); 往往很忙 (thường bận); 偶尔去 (thỉnh thoảng đi); 再次确认 (xác nhận lần nữa); 老忘记 (hay quên).',
(392,10):'故意迟到 (cố tình đến muộn); 互相帮助 (giúp nhau); 相互理解 (hiểu nhau).',
(392,12):'也许会来 (có thể sẽ tới); 恐怕来不了 (e không đến được).',
(392,13):'这么多钱才够 (nhiều tiền thế mới đủ); 我就不去 (tôi nhất quyết không đi); 并不容易 (thực ra không dễ); 她还不错 (cô ấy khá tốt); 竟然成功了 (không ngờ đã thành công); 究竟怎么办 (rốt cuộc làm sao); 正好有空 (vừa đúng lúc rảnh); 到底去哪儿 (rốt cuộc đi đâu); 难道你不懂吗 (chẳng lẽ bạn không hiểu); 千万别迟到 (nhất định đừng muộn); 确实方便 (quả thật tiện); 只好等待 (đành chờ); 差点儿忘了 (suýt quên).',
(392,14):'自去年起 (từ năm ngoái); 当春天来临时 (khi xuân tới); 由此进入 (đi vào từ đây); 随着气温升高 (cùng với việc nhiệt độ tăng); 等天亮 (đợi trời sáng).',
(392,15):'将文件存好 (cất kỹ tài liệu); 由小李负责 (do Tiểu Lý phụ trách); 手机叫人拿走了 (điện thoại bị người ta lấy đi); 雨伞让他拿走了 (ô bị anh ấy lấy mất).',
(392,17):'对于这个问题 (đối với vấn đề này); 与同事商量 (bàn với đồng nghiệp).',
(392,18):'作为负责人 (với tư cách người phụ trách); 按规定操作 (thao tác theo quy định); 按照要求完成 (hoàn thành đúng yêu cầu).',
(392,19):'检查并记录 (kiểm tra và ghi lại); 短小而实用 (nhỏ gọn và hữu ích); 质量与安全 (chất lượng và an toàn).',
(392,20):'此外还有一项任务 (ngoài ra còn một nhiệm vụ); 他很忙，而我有空 (anh ấy bận, còn tôi rảnh); 既然来了，就听听吧 (đã đến thì nghe thử); 甚至笑出了声 (thậm chí bật cười thành tiếng); 不过时间不多 (nhưng thời gian không nhiều); 并且已经确认 (và đã xác nhận); 不光要看，还要练 (không chỉ xem mà còn luyện); 不仅便宜，而且好用 (không chỉ rẻ mà còn dễ dùng); 另外还有费用 (ngoài ra còn chi phí); 要是下雨，就别出门 (nếu mưa thì đừng ra ngoài); 因此没能赶上 (vì thế không kịp); 由于下雨，比赛取消了 (do mưa, trận đấu bị hủy); 加上他经验丰富 (thêm vào đó anh ấy giàu kinh nghiệm).',
(392,21):'米、面等食品 (thực phẩm như gạo, mì v.v.); 参赛者 (người dự thi); 成功之路 (con đường thành công); 就是他 (chính là anh ấy).',
(392,22):'啊，原来如此！(à, thì ra vậy!); 嗯，我同意 (ừ, tôi đồng ý).',
(393,19):'急死了 (sốt ruột chết đi được); 头疼得厉害 (đau đầu dữ dội).',
(393,20):'吃得了 (ăn nổi); 吃不了 (không ăn nổi).',
(393,21):'难道你不想试试吗？(chẳng lẽ bạn không muốn thử sao?)',
(393,22):'怎么会这样？(sao lại có thể như vậy?); 谁不希望成功？(ai mà chẳng mong thành công?).',
(394,32):'三点五 = 3,5; 四分之三 = 3/4; 百分之六十 = 60%; 两倍 = gấp đôi.',
}
# Original ID/lesson preserved. Crosswalk includes its official occurrence.
crosswalk.append({'printed_page':394,'pdf_page':397,'source':source(394),'group':'复句 / 让步复句','point':'即使……，也……','lesson_id':'g_jishi_ye_01','existing':True})
for p in [392,393,394]:
  for i,l in enumerate((D/f'grammar_{p}.txt').read_text().splitlines(),1):
    vals=l.split('|')
    assert len(vals)==9,(p,i,len(vals))
    patt,name,form,use,trap,wrong,right,why,vi=vals
    assert wrong!=right and all(v.strip() for v in vals)
    id=f'g_hsk4_2025_p{p}_{i:02}'
    ref=source(p)
    if (p,i) in group_examples: use+=' '+group_examples[p,i]
    row={'id':id,'pattern':patt,'name_vi':name,'hsk30_level':4,'tier2':{'formula':form,'when_to_use':use,'vn_trap':trap,'contrast_pair':{'wrong_zh':wrong,'right_zh':right,'why_vi':why}},
           'audit':{'source':[ref,'ai-authored-v0.5'],'verified':False,'review_note':f'Phạm vi khớp đề cương HSK 11/2025, trang in {p}. Giải thích, câu đối chiếu và bản dịch do AI biên soạn; chưa qua giáo viên/bản ngữ.','fields':{'grammar':{'verified':False,'source':[ref,'ai-authored-v0.5']},'native_review':{'verified':False,'source':[]}}}}
    data.append(row)
    ex[id]={'listening':{'text_zh':right,'reference_vi':vi},'production':{'prompt_vi':vi,'reference_zh':right}}
    crosswalk.append({'printed_page':p,'pdf_page':absolute_page(p),'source':ref,'group':group_names[p][i-1],'point':source_detail.get((p,i),patt),'lesson_id':id,'existing':False})
assert len(set(g['id'] for g in data))==len(data)
assert len(set(x['lesson_id'] for x in crosswalk))==len(crosswalk)
assert set(ex)=={g['id'] for g in data}
Draft202012Validator(json.loads((I/'../v03/schemas/grammar_master.schema.json').read_text())).validate(data)
for name,obj in [('grammar.json',data),('grammar_ex.json',ex),('grammar_crosswalk.json',{'source':S,'pdf_sha256':'d8b6646599bc9a0c9616a4cb06d4b37461f8792f70a3171016d00fcd8eda09ad','printed_pages':[392,393,394],'scope':'Mỗi dòng nhóm từ loại và mỗi mẫu/công thức đánh số hoặc tách dòng được chuyển thành một bài (94 bài HSK4, 93 mới + một bài cũ); không khẳng định đây là số lượng điểm chính thức. Các mục từ trong một nhóm có ví dụ ngắn trong giải thích của bài. Ba cấu trúc HSK3 gốc vẫn được giữ. Crosswalk ghi một hàng mỗi bài.','total_hsk4_lessons':len(crosswalk),'rows':sorted(crosswalk,key=lambda x:(x['printed_page'],x['lesson_id']))})]:
 (D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print('PASS: grammar schema, ID/exercise links and scope; total',len(data),'HSK4',sum(g['hsk30_level']==4 for g in data),'pages',{p:sum(x['printed_page']==p for x in crosswalk) for p in [392,393,394]})
