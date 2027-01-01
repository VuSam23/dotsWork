import json,pathlib,collections
P=pathlib.Path(__file__).resolve().parent
patch=json.loads((P/'vocab_patch.json').read_text())
audit=json.loads((P/'vocab_audit.json').read_text())
rows=audit['rows']
overrides={
'v_hsk25_1139':dict(zh='他把水倒进杯子里。',pinyin='Tā bǎ shuǐ dào jìn bēizi lǐ.',en='He pours the water into the cup.',vi='Anh ấy rót nước vào cốc.',source='ai-original-v0.5'),
'v_hsk25_1569':dict(zh='锻炼对身体起到很好的作用。',pinyin='Duànliàn duì shēntǐ qǐdào hěn hǎo de zuòyòng.',en='Exercise has a very positive effect on the body.',vi='Tập thể dục có tác dụng rất tốt đối với cơ thể.',source='ai-original-v0.5'),
}
note={
'v_hsk25_1139':'Ví dụ cũ 吹倒 đọc dǎo (đổ ngã), không phải dào (rót, lật úp). Thay bằng câu tự biên soạn có dào.',
'v_hsk25_1246':'Ví dụ ghi gège (âm nhẹ) mà đầu mục đề cương ghi gègè. Giữ bản chính, ghi khác biệt là biến thể âm nhẹ; chưa xác nhận phát âm bản ngữ.',
'v_hsk25_1450':'Ví dụ ghi láibùjí, đầu mục đề cương láibují với âm nhẹ bu; giữ bản chính và ghi chú khác biệt, không tự sửa thanh điệu nguồn.',
'v_hsk25_1650':'省1 là danh từ chỉ tỉnh; nghĩa tiết kiệm, lược bỏ của động từ không phù hợp với từ loại mục này. Nghĩa gốc vẫn lưu.',
'v_hsk25_1755':'Tập trung nghĩa đẩy, đề cử, thúc đẩy; bản ghi từ điển còn nhiều nghĩa như trì hoãn và từ chối, lưu nguyên nghĩa thô.',
'v_hsk25_1569':'Câu cũ 锻炼起到了健康的作用 hơi gượng, thay bằng câu diễn đạt tác dụng tốt đối với cơ thể.',
}
seen=set()
for line in (P/'vocab_matched.tsv').read_text().splitlines():
 n,h,vi=line.split('\t'); row=rows[int(n)-1]; id=row['id']
 assert row['hanzi']==h and id not in seen and id not in patch
 seen.add(id)
 new=dict(meaning_vi=vi,meaning_vi_original=row['meaning_vi_original'],review_status='ai_context_reviewed',ready_for_study=True,notes=note.get(id,'Nghĩa học ưu tiên theo từ loại, gloss trong danh sách HSK và ví dụ. Nghĩa từ điển gốc được giữ riêng; các cách dùng phụ có thể đối chiếu khi cần.'),audit_flags=row['flags'],provenance=['existing_hsk30-2025','existing_hsk3-vocabulary','existing_cc-cedict/cvdict','AI contextual synthesis'],human_verified=False,native_verified=False)
 if id in overrides:new['example_override']=overrides[id]
 patch[id]=new
 row['action']='contextual_short_gloss_preserved_original'
 row['meaning_vi_revised']=vi
 row['notes']=new['notes']
audit['reviewed_flagged']=len(seen)
audit['unflagged_not_manually_reviewed']=904-len(seen)
audit['example_overrides']=list(overrides)
audit['caution']='No human review, flags are heuristics. Unflagged entries were not comprehensively assessed. Revised short glosses are context-first learning annotations, not replacements for full dictionary senses.'
(P/'vocab_audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2))
(P/'vocab_patch.json').write_text(json.dumps(patch,ensure_ascii=False,indent=2))
print('patch count',len(patch),'pending 96; reviewed flagged',len(seen))
