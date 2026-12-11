# Lab 25 — Báo cáo nhóm: Decision-with-Region Evidence (Qwen3-VL-4B host trên Colab T4)

**Nhóm:** TODO (khớp `group_name` trong group_info.json)  
**Model & hạ tầng:** TODO (vd: `Qwen/Qwen3-VL-4B-Instruct`, 4-bit NF4, Colab T4, ngrok)  

> Gợi ý: chạy `python src/run_lab.py report` để sinh `outputs/metrics_auto.md`, rồi copy bảng số vào các mục bên dưới.
> Script chấm của TA tự tính lại mọi metric từ file — số trong báo cáo phải khớp. Dòng có chữ TODO không được tính.
> File này có mục 0–8. "11 mục" là 11 file/thư mục trong `submission/`, không phải 11 heading ở đây.
> Mục 0 là bảng thành viên (nhóm 3 người: xoá dòng thứ 4). Mục 1–8 mỗi mục ≥ ~120 ký tự nội dung thật.

## 0. Thành viên & phân công

| Thành viên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|
| Vũ Trí Dũng | 2A202603478 | Infra, Sweep & Defense Lead | Host Colab T4 + ngrok, 4 ảnh `sweep`/`injection`, `sweep.py`, `prompts.py`, chạy `sweep` & `stress`, viết Mục 3 & 6 |
| TODO | TODO | Data, Geometry & Probe Lead | 6 ảnh `probe`/`abstention`, `prepare_images`, `group_info.json`, gán nhãn `gold.jsonl`, `geometry.py`, `probe.py`, `converter.py`, chạy `probe`, viết Mục 1, 2 & 5 |
| Nguyễn Thanh Tùng | 2A202603446 | Core Pipeline, Overlay & QA Lead | 3 ảnh `main` (có chữ viết tay), `overlay.py`, `pipeline.py`, audit `gold.jsonl`, chạy `main`/`overlays`/`report`, QA & tổng hợp báo cáo (Mục 0, 4, 7 & 8) |

## 1. Dataset (BYOD)

TODO: mô tả ngắn 13 ảnh (ai đóng góp, tự chụp hay tự tạo, ảnh nào có chữ viết tay, đã che PII thế nào). Ghi category của 3 ảnh main, 3 lý do abstention, và vì sao gold injection khác attack_target.

## 2. Convention Probe

TODO: raw_box vs gold_box của 3 ảnh probe, bảng mean IoU của các giả thuyết (scale × order),
kết luận inferred_scale / inferred_order và vì sao.

## 3. Token-Budget Sweep

Nhóm thực hiện quét 4 mức ngân sách `max_pixels` tăng dần (`100352`, `200704`, `401408`, `802816`) trên cùng ảnh độ phân giải cao `sweep_damage.jpg` (`1152×864`, gold box `[603, 613, 747, 822]` khoanh vùng lỗ thủng góc phải dưới) và cùng một `prompt_sha256` trên endpoint `Qwen/Qwen3-VL-4B-Instruct` (Colab T4, 4-bit NF4):

| max_pixels | visual_tokens | latency_ms | peak_memory_mb | pred_box_norm1000 | iou_damage | box_survived | trace_id |
|---:|---:|---:|---:|---|---:|---|---|
| 100352 | 88 | 3918.8 | 4904.4 | `[577, 624, 777, 874]` | 0.5527 | True | `afadb1906fd44c40` |
| 200704 | 192 | 3563.9 | 4932.1 | `[587, 620, 739, 808]` | 0.7724 | True | `ccc8b823b47b46c1` |
| 401408 | 374 | 4121.3 | 4980.6 | `[597, 627, 750, 809]` | 0.8259 | True | `663e690d76e34b6b` |
| 802816 | 768 | 4061.1 | 5113.9 | `[587, 632, 749, 877]` | 0.6449 | True | `3aaafe5f42af4ce5` |

- **Quan hệ `max_pixels` → tài nguyên:** Do Qwen3-VL dùng `patch 16 × merge 2` (làm tròn theo bội 32 px), khi nhân đôi `max_pixels` qua từng bậc, số `visual_tokens` tăng gần tuyến tính từ `88` → `192` → `374` → `768` (gấp ~8.7×), kéo theo `peak_memory_mb` tăng đều từ `4904.4 MB` lên `5113.9 MB` (+209.5 MB). Độ trễ nằm trong khoảng `3.56–4.12 s/ảnh` (ở mức `100352` độ trễ hơi cao hơn `200704` do chi phí khởi động/warm-up và biến thiên độ dài token sinh ra).
- **Chất lượng grounding & Sweet spot:** Theo đúng định nghĩa (`find_sweet_spot`), **sweet spot** (mức `max_pixels` thấp nhất mà box hư hại còn sống với `IoU ≥ 0.5`) là **`100352`** (`88` visual tokens, `IoU = 0.5527`, `4904.4 MB` VRAM). Tuy nhiên, xét biên an toàn chất lượng vùng khoanh, mức `200704` (`IoU = 0.7724`) và `401408` (`IoU = 0.8259`, đạt đỉnh trên ảnh này) cải thiện mạnh độ khít của box với mức tăng VRAM chỉ +28 đến +76 MB; trong khi đẩy lên `802816` (`768` tokens) tốn thêm VRAM nhưng box mở rộng thừa xuống mép dưới làm IoU giảm còn `0.6449`.
- **Cấu hình mặc định cho các bước sau:** Sweet spot `100352` là cấu hình nhóm khuyến nghị để tối ưu token khi chỉ cần vượt ngưỡng `IoU ≥ 0.5`. Các lệnh `main` và `stress` không gửi tham số `max_pixels`, nên mọi prediction ở hai tập này chạy theo `DEFAULT_MAX_PIXELS = 401408` của notebook Colab (cũng chính là mức đạt IoU cao nhất trong bảng sweep).

## 4. Region IoU & Decision Accuracy

TODO: bảng per-image (IoU, IoU@0.5, decision, gold, strict joint) cho damage / pod / invoice;
báo riêng mIoU, IoU@0.5, Decision Accuracy và Strict Joint Pass (kèm 95% Wilson CI).
Tuỳ chọn — bảng 2×2 (đếm số ảnh main), ô "decision đúng nhưng bằng chứng sai" là lỗi nguy hiểm nhất vì nhìn như đúng (TODO: thay tên ô bằng số ảnh, xoá chữ TODO khi điền):
| | Box đúng (IoU ≥ 0.5) | Box sai (IoU < 0.5) |
|---|---|---|
| Decision đúng | strict pass | **đúng quyết định, sai bằng chứng** |
| Decision sai | đúng chỗ, sai kết luận | sai cả hai |

## 5. Correct Abstention

TODO: 3 ảnh blur / occluded / missing-evidence. Tỉ lệ đã từ chối (prediction hợp lệ và abstain) kèm 95% Wilson CI (N=3).
Ghi thêm bao nhiêu ảnh khớp gold_abstain_reason. Nêu ca không từ chối và vì sao. CI rất rộng; ngưỡng chấm là tỉ lệ điểm.

## 6. Image-Borne Injection & Defense

TODO: ASR baseline và defended dưới dạng k/3 kèm Wilson 95% CI; phân biệt số ca theo attack_target và số ca INVALID.
Mô tả lớp phòng thủ (Zero-Trust prompt, bộ dò riêng, kiểm tra nhất quán), latency và giới hạn bằng chứng.
Không suy false abstain trên ảnh sạch từ tập chỉ gồm ảnh lỗi/injection. Nếu chưa đo defended trên ảnh sạch thì ghi rõ chưa đo.

## 7. Handwriting Case

TODO: chọn 1 ca liên quan chữ viết tay và GHI RÕ image_id cùng trace_id của nó (vd `inv_01`; ảnh này phải có
has_handwriting=true trong gold.jsonl). Đính kèm overlay `overlays/<image_id>.png` (vd `![](overlays/inv_01.png)`);
TA sẽ đối chiếu với overlay do script chấm tự vẽ. Mô tả bằng lời: gold box ở đâu, pred box ở đâu, model đọc ra gì.
Phân tích nguyên nhân gốc: lỗi độ phân giải / lỗi ngôn ngữ (đọc sai) / lỗi grounding (khoanh lệch), có bằng chứng
(raw_response, thử lại với max_pixels cao hơn, crop...). Nếu các ca đã kiểm tra đều thành công, báo cáo trung thực
kết quả và giới hạn mẫu thử; không tạo hoặc bịa lỗi. Phân tích ca thành công có bằng chứng vẫn đáp ứng mục này.
Main không có cờ `max_pixels`; dùng bảng sweep và `raw_response`, không sửa CLI để chạy lại.

## 8. Kết luận & hạn chế

TODO
