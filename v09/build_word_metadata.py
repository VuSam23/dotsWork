"""Conservative AI contextual annotations: no invented dictionary fields.
POS and lexical senses are from the user's existing v0.5 HSK dataset.
Non-verbs / monosyllabic verbs are not two-part separable verbs by definition.
Explicit affirmative examples are original grammar diagnostics, not citations.
"""
import json, pathlib, collections
root=pathlib.Path(__file__).resolve().parent.parent
out=pathlib.Path(__file__).resolve().parent
words=[w for w in json.load(open(root/'dist/hsk/vocab_master.json')) if w['hsk30_level']==4]
yes={
'打招呼':'打了个招呼','开玩笑':'开了个玩笑','办事':'办了一件事','报名':'报了名','毕业':'毕了业','吃惊':'吃了一惊','出差':'出了一次差','打工':'打过工','打折':'打九折','打针':'打了一针','道歉':'道了歉','登机':'登了机','点名':'点了名','点头':'点了点头','度假':'度了个假','干杯':'干了一杯','干活儿':'干了半天活儿','购物':'购了些物（较少用，常说买东西）','回信':'回了一封信','获奖':'获了奖','加班':'加了两小时班','加油':'加了油（加燃料义）','健身':'健了身（较口语，常说锻炼）','结账':'结了账','举例':'举了个例子','聚餐':'聚了一次餐（较少用）','聚会':'聚了个会（较口语）','理发':'理了发','排队':'排了半天队','入学':'入了学','散步':'散了个步','扫码':'扫了码','上门':'上了门','收费':'收了费','受伤':'受了伤','抬头':'抬了抬头','体检':'体了检（较不常见，常说做了体检）','停车':'停了车','着火':'着了火','做梦':'做了个梦','演出':'演了出戏（注意具体义项）','约会':'约了会（较少用）','自习':'自了习（较少用）'}
# Remove uncertain or noncanonical forms from definite positive subset.
uncertain_yes={'购物','健身','聚餐','聚会','体检','演出','约会','自习','干杯','入学','上门','扫码','获奖','登机','收费','加油'}
yes={k:v for k,v in yes.items() if k not in uncertain_yes}
# Compounds reviewed as not conventionally classified as verb-object separable
# verbs for the listed sense. This is AI language annotation rather than
# an attested external lexicographic classification.
no=set('安排 办理 保护 保证 报考 便于 表示 表现 表扬 播放 不便 不断 不够 不如 参观 查看 查找 产生 超过 成为 乘坐 出现 出行 出租 错过 答应 达到 打败 打扰 打印 到来 低于 调查 发出 发送 翻译 反对 放弃 放松 分为 符合 复印 负责 改变 感动 感觉 赶上 感受 感谢 高于 购买 估计 鼓励 观看 管理 广播 规定 后悔 怀疑 换乘 回复 回忆 活动 获得 获取 激动 积累 计划 继续 加快 加强 加入 减轻 减少 建议 降低 降落 交流 教育 叫作 接受 接着 节约 解释 进入 进行 禁止 经历 竞争 举办 举行 拒绝 距离 考虑 肯定 恐怕 来不及 来得及 浪费 理解 联系 留下 流行 路过 旅行 麻烦 梦想 免费 面对 面试 难忘 能够 判断 批评 起到 庆祝 区别 取得 取消 缺少 入住 商量 申请 失败 失去 失望 使用 适合 适应 收入 收拾 收听 受不了 熟悉 说明 随便 讨论 讨厌 提出 提到 提供 提前 提醒 填写 停止 通过 通知 推迟 推出 外出 网购 污染 无法 误会 吸引 下降 羡慕 现有 相比 辛苦 兴奋 修理 严格 研究 演唱 养成 邀请 引起 赢得 应聘 用来 用于 游玩 有效 有着 预习 原谅 远离 阅读 允许 暂停 增加 增长 招聘 整理 证明 支持 支付 值得 指出 重视 祝贺 转发 转机 自信 自学 总结 尊重 作为 例如 咳嗽 客气 暖和 热闹 所有 晚安 笑话 演出 再说 自习 左右 作用 此次 零下 能否 十字路口'.split())
spoken=set('啊 嗯 不客气 打扰 好吧 好久不见 老实说 不怎么 说不定 难道 千万 恐怕 差点儿 有的是 赶快 赶紧 只好 哎呀 哦 哎 呀 嘿 哈哈 喂 小心 笨 棒 乖 烦 随便 讨厌 弄 逛 辛苦 气 干活儿 伙计 姑娘 大爷 奶奶 爷爷 宝宝 逗 够 猜 瞧 咱们 当然 别客气 没事儿 剩 啥 啦 吧'.split())
written=set('此外 由于 因此 然而 既然 反之 并且 从而 与 此 之 者 乃 仅 仅仅 至少 将 将要 依据 作为 现有 现行 以及 对于 取决于 例如 包括 相关 规定 证明 申请 审核 批准 予以 颁布 实施 执行 实现 决议 条例 规章 颁发 发布 颁奖 现状 目前 先前 其 其中 该 所有 所谓 如今 同时 截止 致 尤其 确实 由 使 允许 禁止 予 按照 依照 随着 相比 特此 参阅 附近 概念 原则 依据 现象 理论 研究 调查 数据 统计 方面 领域 程度 现有 有效 用于'.split())
workplace=set('办公 办公室 加班 工厂 工地 工人 工作 经理 管理 员工 同事 部门 生产 产品 材料 质量 标准 合格 检查 检验 安排 负责 任务 计划 报告 表格 文件 会议 规定 培训 申请 招聘 应聘 面试 工资 待遇 车间 机器 设备 技术 效率 故障 维修 复印 打印 订单 合同 业务 项目 客户 业务员 商店 商业 公司 行业 销售 收费 结账 工具 安检 采购 运输 交货 值班 出差 现场 安全 经理 经营 职业 职位 职工 职务'.split())
data={}
for w in words:
 id=w['id'];z=w['hanzi'];pos=w['part_of_speech'];flags=[]
 if z in yes:
  sep=True;reason='Mẫu kiểm tra tách do AI biên soạn: '+yes[z]+'; kết cấu động–tân chèn được thành phần, chưa được giáo viên duyệt.';sstat='ai_reviewed'
 elif '动' not in pos and pos:
  sep=False;reason='Theo từ loại HSK của mục này, không phải động từ ly hợp.';sstat='auto_checked'
 elif len(z)==1 and '动' in pos:
  sep=False;reason='Động từ đơn âm tiết không có hai thành tố để tách.';sstat='auto_checked'
 elif z in no:
  sep=False;reason='AI đối chiếu từ loại và cách dùng: không phân loại là động từ ly hợp động–tân thông dụng trong nghĩa này.';sstat='ai_reviewed'
 else:
  sep=None;reason='Chưa đủ căn cứ xác định khả năng tách theo từng nghĩa; không ép true/false.';sstat='needs_review';flags.append('is_separable')
 if z in spoken:reg='spoken';rnote='Thiên khẩu ngữ; không loại bỏ cách dùng văn viết.'
 elif z in written:reg='written';rnote='Thiên văn viết/trang trọng; vẫn có thể xuất hiện trong lời nói.'
 elif z in workplace:reg='workplace';rnote='Ưu tiên bối cảnh công việc; không có nghĩa chỉ dùng ở nơi làm việc.'
 else:
  reg='neutral';rnote='Nhãn trung tính tạm thời theo từ loại/nghĩa nguồn, không phải xác nhận ngữ vực từ ngữ liệu.'
 data[id]={'is_separable':sep,'separable_status':sstat,'separable_note':reason,'register':reg,'register_status':'ai_reviewed' if z in spoken|written|workplace else 'auto_checked','register_note':rnote,'native_reviewed':False,'needs_review':flags,'source':['HSK 3.0 11/2025 part_of_speech','existing source meaning/context','AI linguistic rules, not external certification']}
assert len(data)==1000
(out/'word_metadata_initial.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
audit={'count':len(data),'separable':dict(collections.Counter(str(x['is_separable']) for x in data.values())),'register':dict(collections.Counter(x['register'] for x in data.values())),'needs_review':[k for k,v in data.items() if v['needs_review']],'note':'Register neutral is default unmarked auto classification, not independent lexicographic verification. Explicit classifications are AI judgement.'}
(out/'word_metadata_initial_audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2))
print({k:v for k,v in audit.items() if k!='needs_review'})
