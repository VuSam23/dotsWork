# Vòng 23 — rà bài 68–75 (không áp dụng)

8 bài, 48 lượt thoại, 16 câu đọc, 32 nhóm bài cuối; 120–147 chữ Hán/bài, 9–24 ID HSK4/bài. 44 đề xuất: 20 trường hiện có (10 đọc, 8 reorder, 2 VI), 24 overlay, 0 hold audio. Tích lũy 430 đề xuất, 72/74 bài của đợt 4–77. Toàn bộ native_reviewed:false. Không sửa chính văn Hán, MP3, dist.

## Đáng ưu tiên
- Bài 69 Q1 `ctx_x_online_course_011`: đáp án 线下课程 trước đây là phương án duy nhất có dạng nhãn khóa học, độ dài [11,9,14,9,4]. Đổi bốn nhiễu sang nhãn loại khóa, tất cả 4 chữ. Không chỉ đoán phương án ngắn. Bài 71 Q2 trước có nhiễu vô lý mang hiện vật về nhà; thay phương án cùng cách tìm hiểu hiện vật nhưng không được nêu trong bài.
- Bài 68 Q2 trước có đáp án sai hiển nhiên như mua thêm/dùng nhiều; thay bằng hoạt động trao đổi với bác sĩ khác lời được kể. Chỉ câu đọc hư cấu, không tư vấn y tế. Bài 68 l06 羡慕别人用什么: ý không cần ao ước dùng theo đồ của người khác; VI hiện dễ đọc sai ý.
- Bài 70 Q1 tất cả nhiễu mới cùng yêu cầu người ký thay vì “viết một con số/quốc tịch”. Học ngôn ngữ theo bài, không dùng làm hướng dẫn làm giấy tờ thực tế. Bài 72 Q2 mỗi lựa chọn có hai vế thái độ; bài 73 Q1 cùng mục đích dùng máy; bài 74 Q1 các cách luyện nghe/nói gần nhau; bài 75 Q2 cùng dữ kiện số lượng/ghi bảng. 10 bộ đọc giữ khóa đúng song ngữ.
- Bài 74 `ctx_x_radio_episode_011_l05`: làm rõ lời đùa trực tiếp của bạn (我 trong câu trích là anh bạn, không phải người kể). Hai bản VI giữ nguyên chữ Trung và audio, chờ duyệt.
- 8 reorder: 跟…相比, 一方面/另一方面, 此/任何, 之中/之一, 困死了 khẩu ngữ, 至少, 嗯 trong lời thoại, 两倍 = bằng hai lần. Không tách 之一 thành ký tự rời; không coi ngữ pháp khác thứ tự mẫu là sai. 24 overlay nghe/điền/viết theo tình huống cụ thể và dữ kiện; chưa tích hợp.
- Bài 75 bảng 200, thực tế 100, thiếu 100. Không tự suy ra nguyên nhân sai từ thùng đè, chỉ kể nguồn nói đã tìm ra nguyên nhân. Không trau chuốt câu chữ lặt vặt.

## Kiểm thử
- preserve.py PASS, diff dist/gate với P0 bằng 0. Validator PASS 44 đề xuất, 8 fixture âm bị từ chối.
- Chrome headless 390×844 8/8: passage khớp, đủ 4 loại bài, nghe sai giấu chữ/đúng mới hiện, điền đối chiếu, xếp nguồn đúng, 0 lỗi console/tràn ngang; FSRS QA nguyên, 2 ảnh. Chỉ runtime nguồn, overlay chưa áp dụng, không xác nhận nghe bằng tai người hay kết quả học.
