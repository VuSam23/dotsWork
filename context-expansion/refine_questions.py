"""Refine distractors in the authored question rows. All correct choices remain unchanged."""
from pathlib import Path
revisions={
'各小组在干活儿之前要做什么？':[
('领取新的材料','Nhận vật liệu mới'),('清点完成的货','Đếm hàng đã hoàn thành'),('调整工作时间','Điều chỉnh giờ làm'),('通知顾客来取货','Báo khách đến lấy hàng')],
'检验员为什么要记录数字？':[
('为了计算工人的工资','Để tính lương công nhân'),('为了比较不同顾客的需求','Để so sánh nhu cầu khách'),('为了安排下次发货的时间','Để sắp xếp giờ giao đợt sau'),('为了统计当天完成的商品数量','Để thống kê số hàng làm xong trong ngày')],
'小伙子觉得头晕以后，同事先让他做什么？':[
('先去打开门和窗','Trước hết mở cửa'),('先给负责人说明情况','Trước hết báo tình hình'),('先喝水，再回到原来的地方','Uống nước rồi về chỗ cũ'),('先检查自己的工作是否完成','Trước hết kiểm tra xong việc chưa')],
'墙上的图有什么用？':[
('说明各种工具的价格','Cho biết giá từng dụng cụ'),('说明三排桌子的大小','Cho biết kích thước ba dãy bàn'),('记录工人每天的使用时间','Ghi thời gian sử dụng mỗi ngày'),('显示工具的总数量','Hiển thị tổng số dụng cụ')],
'工人到外面以后做了什么？':[
('检查大家的工作是否完成','Kiểm tra công việc xong chưa'),('请负责人进去看仓库','Nhờ người phụ trách vào xem kho'),('记录离开仓库的时间','Ghi giờ rời kho'),('给其他小组安排工作','Sắp xếp việc cho nhóm khác')],
'说话人最后为什么选白班？':[
('白班每个月能赚更多钱','Ca ngày kiếm nhiều tiền hơn'),('公司不再安排夜班','Công ty không còn ca đêm'),('白班不用干任何活儿','Ca ngày không phải làm gì'),('白班工作的地方离家更近','Chỗ làm ca ngày gần nhà hơn')],
'教师最先让大家接触什么内容？':[
('一道试题','Một câu kiểm tra'),('各项工作的详细顺序','Thứ tự chi tiết công việc'),('一份关于工作习惯的表','Bảng về thói quen làm việc'),('其他员工提出的问题','Các câu hỏi do công nhân khác nêu')],
'下课前员工必须做到什么？':[
('完成一段自己的教学视频','Hoàn thành video giảng dạy của mình'),('介绍三种工作习惯','Giới thiệu ba thói quen công việc'),('向老师提出一个问题','Đặt một câu hỏi cho giáo viên'),('把整门课程的重点写下来','Viết lại mọi trọng điểm của khóa học')],
'上一班有什么事情没完成？':[
('一项材料准备工作','Một mục chuẩn bị vật liệu'),('一次设备修理','Một lần sửa thiết bị'),('一张工作时间表','Một bảng giờ làm'),('给负责人的情况说明','Báo tình hình cho người phụ trách')],
'说话人去医院主要是因为什么？':[
('肚子疼，不能吃饭','Đau bụng không ăn được'),('背部疼，睡不着觉','Đau lưng không ngủ được'),('发高烧，已经好几天','Sốt cao đã vài ngày'),('手受伤，需要打针','Tay bị thương cần tiêm')],
'男士在路上做了什么？':[
('把少年直接送回家','Đưa thiếu niên thẳng về nhà'),('让母亲自己去找医院','Bảo mẹ tự tìm bệnh viện'),('给少年买了药','Mua thuốc cho thiếu niên'),('停下来陪母亲等车','Dừng lại cùng người mẹ đợi xe')],
'母亲对男士有什么感受？':[
('感谢他，但担心费用太高','Cảm ơn nhưng lo phí quá cao'),('认为他来得太迟了','Cho rằng anh đến muộn'),('觉得他应该先送孩子回家','Thấy anh nên đưa trẻ về nhà trước'),('感谢他，但不想去医院','Cảm ơn nhưng không muốn tới bệnh viện')],
'哥哥教说话人先做什么？':[
('把油倒进锅','Rót dầu vào chảo'),('把肉切好','Cắt thịt'),('先把火开大','Bật lửa to trước'),('先准备做好的饭菜','Chuẩn bị đồ ăn nấu sẵn trước')],
'为什么火不能太大？':[
('肉会变得太硬','Thịt sẽ trở nên quá cứng'),('锅里的油会不够用','Dầu trong chảo không đủ'),('会让菜煮得太慢','Rau sẽ chín quá chậm'),('会影响肉的颜色','Ảnh hưởng màu thịt')],
'说话人最后的决定是什么？':[
('先买一件再看看质量','Mua thử một món xem chất lượng'),('让网友替自己付款','Nhờ bạn mạng trả tiền thay'),('去另一家买同样的商品','Mua hàng giống vậy ở cửa hàng khác'),('等店家推出更低的价格','Đợi cửa hàng đưa giá thấp hơn')],
'说话人今天为什么跑到车站？':[
('怕公共汽车提前开走','Sợ xe buýt khởi hành sớm'),('要去车站拿忘掉的包','Đến trạm lấy túi bỏ quên'),('上错车以后想换车','Lên sai xe muốn đổi'),('公司临时改变了上班时间','Công ty đột ngột đổi giờ làm')],
'老师怎样帮助他复习？':[
('让他只复习期末学过的内容','Chỉ ôn nội dung đã học cuối kỳ'),('把所有答错的题重新抄一遍','Chép lại toàn bộ câu làm sai'),('让他先学习新的内容','Học nội dung mới trước'),('每天给他做一次完整的考试','Mỗi ngày làm một đề thi hoàn chỉnh')],
'大家在食堂做了什么？':[
('按班级介绍活动内容','Giới thiệu hoạt động theo lớp'),('和老师一起练普通话','Luyện tiếng phổ thông cùng giáo viên'),('一起讨论暑假的计划','Cùng bàn kế hoạch nghỉ hè'),('自己选择座位直接吃饭','Tự chọn chỗ ngồi ăn ngay')],
'为什么说话人感到意外？':[
('同事比约定早到很久','Đồng nghiệp đến sớm hơn hẹn rất lâu'),('同事很快就累了','Đồng nghiệp nhanh chóng mệt'),('同事改变了运动计划','Đồng nghiệp đổi kế hoạch vận động'),('同事带来了其他球友','Đồng nghiệp đưa thêm bạn chơi')],
'父亲为什么叫孩子安静？':[
('方便孩子自己拍照','Để con tự chụp ảnh thuận tiện'),('让孩子听清动物园的介绍','Để con nghe rõ giới thiệu sở thú'),('因为附近有人正在休息','Vì có người nghỉ gần đó'),('准备带孩子离开动物园','Chuẩn bị đưa con rời sở thú')],
'朋友为约会买了什么？':[
('一盒巧克力','Một hộp sô-cô-la'),('两张电影票','Hai vé xem phim'),('一本给女朋友的书','Một cuốn sách cho bạn gái'),('一张夜景图片','Một tấm ảnh cảnh đêm')],
'朋友认为爱情还包括什么？':[
('经常为对方买贵重礼物','Thường mua quà đắt cho nhau'),('每次约会都给对方惊喜','Mỗi lần hẹn đều làm nhau bất ngờ'),('两个人总有同样的想法','Hai người luôn có cùng suy nghĩ'),('每天一起出去看风景','Mỗi ngày cùng đi ngắm cảnh')],
'说话人为什么愿意抽时间回去？':[
('想看看家乡新开的商店','Muốn xem cửa hàng mới mở ở quê'),('准备在家乡找一份新工作','Định tìm việc mới ở quê'),('要帮孩子买节日礼物','Cần giúp trẻ mua quà ngày lễ'),('想回去参加一次体育活动','Muốn về tham gia hoạt động thể thao')],
'为什么说话人请店员细心一些？':[
('马上要拍一张正式照片','Sắp chụp ảnh chính thức'),('以前理发时受过伤','Trước đây từng bị thương khi cắt tóc'),('希望换成很短的新发型','Muốn đổi sang kiểu tóc rất ngắn'),('想让店员学会新的发型','Muốn nhân viên học kiểu tóc mới')],
'朋友为什么找律师？':[
('想了解办公室的租金规定','Muốn hiểu quy định giá thuê văn phòng'),('想知道如何开一家新公司','Muốn biết cách mở công ty'),('对方不肯在合同上签名','Đối phương không chịu ký hợp đồng'),('需要修改合同的付款日期','Cần sửa ngày thanh toán trong hợp đồng')],
'律师建议他先做什么？':[
('先和对方重新签一份合同','Ký lại hợp đồng với đối phương trước'),('先计算自己付过多少钱','Tính số tiền mình đã trả trước'),('先向对方说明新的要求','Trước hết nêu yêu cầu mới với đối phương'),('先取消原来的合同','Hủy hợp đồng cũ trước')],
'警察怎样确认钱包是他的？':[
('请他写出丢钱包的地点','Bảo viết nơi mất ví'),('请他联系银行确认余额','Bảo liên hệ ngân hàng xác nhận số dư'),('请店员过来认人','Nhờ nhân viên đến nhận diện'),('让他找出以前拍过的钱包照片','Bảo tìm ảnh từng chụp ví')],
'鞋子为什么很快就脏了？':[
('走路时经过了一条小河','Đi qua một con suối nhỏ'),('孩子把喝的水倒在鞋上','Trẻ đổ nước uống lên giày'),('森林里到处是垃圾','Trong rừng đầy rác'),('树上的叶子全掉在鞋上','Lá cây rơi hết lên giày')],
'他们怎样保护环境？':[
('不让孩子靠近树木','Không cho trẻ đến gần cây'),('把掉下来的叶子全部收走','Thu hết lá rụng'),('走完后不再进入森林','Đi xong không vào rừng nữa'),('只允许沿河边走路','Chỉ cho phép đi ven sông')],
'他们为什么没脱外套？':[
('晚上风太大，帽子已经掉了','Gió tối quá mạnh làm mũ rơi'),('要到山上继续走路','Cần lên núi đi tiếp'),('怕外套放在桌子上被吹走','Sợ đặt áo trên bàn bị gió thổi'),('晚上可能要下大雨','Tối có thể mưa lớn')],
'说话人提出了什么具体建议？':[
('让每组制定自己的标准','Mỗi nhóm tự đặt tiêu chuẩn'),('请一个人检查所有材料','Một người kiểm tra mọi vật liệu'),('把每个小组的工作时间缩短','Rút ngắn thời gian mỗi nhóm'),('每天开一次会讨论工作方法','Họp hàng ngày bàn cách làm')],
'关门以前大家做什么？':[
('把所有桶里的水重新装满','Đổ đầy nước vào tất cả thùng'),('把使用过的布拿回家','Mang vải đã dùng về nhà'),('检查窗户打开了多久','Kiểm tra cửa sổ đã mở bao lâu'),('再把房间里的桌子换个地方','Chuyển vị trí các bàn thêm lần nữa')],
'说话人为什么去看医生？':[
('皮肤在运动后受伤','Da bị thương sau vận động'),('洗脸后眼睛开始疼','Mắt đau sau khi rửa mặt'),('使用以前的商品后发烧','Sốt sau khi dùng sản phẩm cũ'),('闻到商品的味道以后头晕','Choáng sau khi ngửi mùi sản phẩm')],
'哪种课程主要提供面对面交流？':[
('两种课程都提供相同的交流方式','Hai khóa cung cấp cách giao tiếp giống nhau'),('只允许在家里学习的课程','Khóa chỉ cho học tại nhà'),('专门播放视频的课程','Khóa chuyên phát video'),('学校还没推出的课程','Khóa trường chưa mở')],
'朋友为什么选择线上班？':[
('线上班有更多面对面交流','Lớp online có nhiều trao đổi trực tiếp hơn'),('朋友觉得线下班的内容太难','Bạn thấy lớp trực tiếp quá khó'),('学校只允许她报名线上班','Trường chỉ cho cô đăng ký online'),('线上课程的费用比较低','Học phí khóa online thấp hơn')],
'参观者可以怎样了解物品？':[
('只看门口的介绍牌','Chỉ xem bảng giới thiệu ở cửa'),('必须先参加统一讲座','Phải dự buổi giảng chung trước'),('只通过购买介绍的书','Chỉ bằng cách mua sách giới thiệu'),('把物品带回家研究','Mang hiện vật về nhà nghiên cứu')],
'说话人买电脑的主要用途是什么？':[
('看视频和玩游戏','Xem video và chơi trò chơi'),('处理网上的商品订单','Xử lý đơn hàng online'),('在家和朋友进行视频交流','Trao đổi video tại nhà với bạn'),('制作很多复杂的图片','Tạo nhiều hình ảnh phức tạp')],
'节目介绍的是哪一种学习方法？':[
('先看完中文再听录音','Đọc tiếng Trung xong mới nghe'),('每天把长句子写很多遍','Mỗi ngày viết câu dài nhiều lần'),('先自己说一句再听原句','Tự nói một câu rồi nghe câu gốc'),('听完节目后查所有生词','Nghe xong tra hết từ mới')],
'这期节目的建议适合怎样练习？':[
('选择比自己水平高很多的内容','Chọn nội dung vượt xa trình độ'),('每天只练同一个句子','Mỗi ngày chỉ luyện một câu'),('不听原句就开始读','Đọc mà không nghe câu gốc'),('一次读完整篇长文章','Đọc cả bài dài trong một lần')]
}
p=Path(__file__).resolve().parent
seen=set()
for f in p.glob('packs-*.txt'):
 lines=[]
 for l in f.read_text().splitlines():
  a=l.split('|')
  if a[0]=='Q' and a[1] in revisions:
   z=a[3].split('~')[0];v=a[4].split('~')[0]
   a[3]='~'.join([z]+[x[0] for x in revisions[a[1]]]);a[4]='~'.join([v]+[x[1] for x in revisions[a[1]]]);seen.add(a[1]);l='|'.join(a)
  lines.append(l)
 f.write_text('\n'.join(lines)+'\n')
assert seen==set(revisions),set(revisions)-seen
print('Refined',len(seen),'questions; correct options unchanged.')
