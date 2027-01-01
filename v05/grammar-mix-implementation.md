# Đề xuất trộn ngữ pháp vào thứ tự giới thiệu mục mới (đã mô phỏng, chưa sửa repo)

Trong Engine.queue, giữ nguyên `due.sort`, nhóm `second`, release, cap và các interval. Thay sort **unseen** bằng thứ tự curriculum; opt-in luôn đứng đầu, không xóa dữ liệu, không bắt buộc học thêm HSK1–3.

```js
// Trong queue(), trước unseen.sort. HSK4 đã có thẻ hợp lệ trong items.
const coreVocab=items.filter(w=>isCore(w)&&!w.pattern)
  .sort((a,b)=>rank(a)-rank(b)); // sort() trên mảng filter mới; giữ input order khi tie.
const coreGrammar=items.filter(w=>isCore(w)&&w.pattern); // phải đưa đúng thứ tự syllabus từ nguồn.
const curriculum=[];let gi=0;
for(let i=0;i<coreVocab.length;i++){
  curriculum.push(coreVocab[i]);
  if((i+1)%5===0 && gi<coreGrammar.length) curriculum.push(coreGrammar[gi++]);
}
curriculum.push(...coreGrammar.slice(gi));
const curriculumOrder=new Map(curriculum.map((w,i)=>[w.id,i]));
unseen.sort((a,b)=>{
 const opted=Number(isOpted(s,b.id))-Number(isOpted(s,a.id));
 if(opted)return opted; // same as old policy.
 const aOrder=curriculumOrder.get(a.id),bOrder=curriculumOrder.get(b.id);
 if(aOrder!==undefined && bOrder!==undefined) return aOrder-bOrder;
 if(aOrder===undefined && bOrder===undefined) return rank(a)-rank(b);
 return aOrder===undefined?1:-1;
});
```

Với baseline tất cả 1000 từ HSK4 giả định có thể học, 76 bài ngữ pháp giả lập cùng nhịp ôn, cùng cap35; 5 seed (42, 101, 1729, 2027, 2026), 365 ngày, khả năng đúng 85%, nghỉ ngày 21–25, khôi phục tới 3 kỹ năng mỗi ngày:

| cap mục mới | Tổng mở TB (min–max) | Từ vựng | Ngữ pháp | Ngày chạm 35 (TB) | Backlog đỉnh (max) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 445,4 (436–456) | 371,6 | 73,8 | 202,2 | 48 |
| 5 | 471,2 (454–481) | 395,4 | 75,8 | 339,2 | 76 |
| 8 | 477,4 (459–487) | 401,4 | 76,0 | 355,2 | 77 |

Lý do vẫn giữ mặc định 2: tăng cap2→5 chỉ thêm ~26 mục/năm trong kịch bản 85% nghỉ 5 ngày, nhưng thêm khoảng 137 ngày chạm trần. 8 thêm ~6 mục trong cả năm so với 5 mà lại gần như ngày nào cũng chạm trần. Nếu người học muốn nhịp 5 mới/ngày thực sự, cần đánh giá cap ôn hoặc mô hình khoảng cách sau khi có dữ liệu thực, không chỉ đổi con số new cap.

Lưu ý: module mô phỏng dùng chính Engine.queue/apply/release và chỉ chèn `simOrder` làm tiêu chí sort unseen; đoạn JS trên tính lại order từ items cho mỗi lần gọi, có thể cache theo phiên và snapshot danh mục nếu muốn. Không thay đổi due rank, lịch opt-in, 35 lượt/ngày, giới hạn 3 kỹ năng khôi phục. Vì mô phỏng ngữ pháp hiện chỉ là 76 mục synthetic, số lượng chính thức chưa được kiểm chứng ở đây và số bài mở không phải số bài thành thạo.
