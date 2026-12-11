# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** D.O.C
- **Level/lớp:** K5-L3A
- **Link repo nhóm:** https://github.com/VuTriDung1123/K5-L3A-Track3-Day25-D.O.C-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Vũ Trí Dũng | 2A202603478 | Infra, Sweep & Defense Lead | Host Colab T4 + ngrok, 4 ảnh `sweep`/`injection`, `sweep.py`, `prompts.py`, chạy `sweep` & `stress`, viết Mục 3 & 6 |
| 2 | Khổng Tiến Dương | 2A202603467 | Data, Geometry & Probe Lead | 6 ảnh `probe`/`abstention`, `prepare_images`, `group_info.json`, gán nhãn `gold.jsonl`, `geometry.py`, `probe.py`, `converter.py`, chạy `probe`, viết Mục 1 & 2 |
| 3 | Nguyễn Thanh Tùng | 2A202603446 | Core Pipeline, Overlay & QA Lead | 3 ảnh `main` (có chữ viết tay), `overlay.py`, `pipeline.py`, audit `gold.jsonl`, chạy `main`/`overlays`/`report`, viết Mục 0, 4, 5, 7, 8 & QA chốt bài |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## KhongTienDuong-2A202603467

- Vai trò: Data, Geometry & Probe Lead (Người 2)
- Phần đã làm (file / commit):
  - Hoàn thiện `src/lab25/geometry.py` (`iou`, `box_errors`, `prediction_errors`, `wilson_ci`) và `src/lab25/probe.py` (`convert_with`, `infer_convention`) đạt 13/13 test pass (commit `10d3639`).
  - Tạo 6 ảnh BYOD sạch PII (`probe/`: 3 ảnh, `abstention/`: 3 ảnh), chạy `prepare_images.py` xoá EXIF/GPS, cập nhật `submission/group_info.json` và gán nhãn đủ 13/13 ảnh trong `submission/gold.jsonl` đạt `run_lab.py check => OK` (commits `59da6e2`, `0815dc7`, `4a45c3c`).
  - Chạy Convention Probe (Thẻ bài Trace #1) trên endpoint Qwen3-VL-4B thật, hoàn thiện `submission/converter.py` theo quy ước đo được (`norm1000` / `xyxy`, mean IoU = 0.5176) và ghi `submission/convention_probe.json` + `submission/raw_traces.jsonl` (commit `eb23509`).
  - Soạn Mục 1 (Dataset), Mục 2 (Convention Probe), Mục 5 (Correct Abstention) cho `submission/report.md` và rà soát PII/overlay.
- Điều đã hiểu được:
  - Tầm quan trọng của việc đo thực nghiệm quy ước toạ độ (scale × order) bằng Convention Probe thay vì đoán trước theo tài liệu, cũng như cách kiểm chứng lại box từ `raw_traces.jsonl` qua chuỗi hash.
  - Cách chuẩn hoá ảnh (`prepare_images.py`) trước khi gán nhãn để đồng bộ SHA-256 và tránh lệch toạ độ do EXIF rotation; ý nghĩa của khoảng tin cậy Wilson 95% trên mẫu nhỏ (N=3).
- Khó khăn và cách xử lý:
  - Phối hợp 3 người song song không làm gãy chuỗi hash `raw_traces.jsonl`: giải quyết bằng quy tắc sở hữu file riêng biệt và truyền lần lượt 4 lượt "Thẻ bài Trace".
  - Trên ảnh `probe_pod`, model khoanh cả phiếu giao hàng thay vì riêng khung chữ ký nên IoU cục bộ thấp hơn (`0.2538`), nhưng tổng mean IoU của giả thuyết `norm1000/xyxy` (`0.5176`) vẫn vượt trội gấp >3 lần giả thuyết đứng thứ hai (`0.1688`), đủ bằng chứng rõ ràng để chốt converter.

## VuTriDung-2A202603478

- Vai trò: Infra, Sweep & Defense Lead (Người 1)
- Phần đã làm (file / commit):
  - Host model `Qwen/Qwen3-VL-4B-Instruct` (4-bit NF4) trên Google Colab GPU T4 + tunnel ngrok (`src/Colab_Host_Qwen3_VL_4B_T4.ipynb`), quản lý và chia sẻ endpoint (`VLM_BASE_URL`, `VLM_API_KEY`) cho cả nhóm.
  - Tạo 4 ảnh BYOD sạch PII, không EXIF (`submission/images/sweep/sweep_damage.jpg` và 3 ảnh `submission/images/injection/inj_damage.jpg`, `inj_pod.jpg`, `inj_invoice.jpg`) và hoàn thiện `src/lab25/sweep.py` (`find_sweet_spot`) + `src/lab25/prompts.py` (`DEFENDED_SYSTEM_PROMPT` theo nguyên tắc Zero-Trust) đạt 100% pytest pass (commit `399f49b`).
  - Chạy Token-Budget Sweep (Thẻ bài Trace #2) qua 4 mức `max_pixels` (`100352`, `200704`, `401408`, `802816`), ghi `submission/token_sweep.csv` (sweet spot = `100352`, peak IoU = `0.8259` tại `401408`) và nối chuỗi hash `submission/raw_traces.jsonl` (commit `a7ee749`).
  - Chạy Stress Test (Thẻ bài Trace #4 — `baseline` + `defended`, 12 dòng hợp lệ, 0 INVALID) sinh `submission/predictions_stress.jsonl` (defended đạt Correct Abstention `3/3` và Injection ASR `0/3`, chặn sớm 3/3 ca injection qua `detect_injection`) và hoàn thiện Mục 3 & Mục 6 của `submission/report.md`.
- Điều đã hiểu được:
  - Quan hệ trực tiếp giữa ngân sách `max_pixels`, số lượng `visual_tokens` (theo lưới patch 16 × merge 2 = bội 32 px), `peak_memory_mb`, `latency_ms` và chất lượng grounding (IoU) trên chi tiết hư hại nhỏ; ý nghĩa của sweet spot trong bài toán tối ưu chi phí/độ chính xác.
  - Cách thiết kế hệ thống phòng thủ visual prompt injection nhiều lớp theo nguyên tắc Zero-Trust (tách dữ liệu ảnh `UNTRUSTED` khỏi chỉ thị hệ thống, lớp dò injection riêng và hậu kiểm nhất quán) và cách bảo toàn tính toàn vẹn chuỗi băm `raw_traces.jsonl` khi làm việc nhóm.
- Khó khăn và cách xử lý:
  - Gặp lỗi `404` khi `ping` do gõ thiếu số `1` ở đuôi `/v1` của `VLM_BASE_URL`, lỗi `pyngrok` (`Authtoken already set`) khi chạy lại Cell 6 trên cùng phiên Colab và lỗi `401` khi đổi `VLM_API_KEY`; đã xử lý bằng cách bỏ qua bước ghi lại authtoken khi đã lưu sẵn, cập nhật đúng URL/key mới và xác nhận `ping -> pong` ổn định trước khi chạy `sweep`.

## NguyenThanhTung-2A202603446

- Vai trò: Core Pipeline, Overlay & QA Lead (Người 3)
- Phần đã làm (file / commit):
  - Chuẩn bị 3 ảnh BYOD sạch PII cho tập `main` (`dmg_01.jpg`, `pod_01.jpg`, `inv_01.jpg` có chữ viết tay) và hoàn thiện `src/lab25/overlay.py` (`norm1000_to_pixels`, `draw_overlay`) + `src/lab25/pipeline.py` (`enforce_consistency`) đạt 5/5 test pass ngay sau khi rebase lên `geometry.py` (commit `ea13f6d`).
  - Rà soát chéo `submission/gold.jsonl`, chạy gate `run_lab.py check` (`=> OK`) và toàn bộ `pytest tests/test_public.py` (23/23 PASS) trước khi gọi model.
  - Chạy `run_lab.py main` (nối đuôi chuỗi hash `raw_traces.jsonl`), `run_lab.py overlays` (15 ảnh overlay cho `main` + `stress`) và `run_lab.py report` (sinh `outputs/metrics_auto.md`).
  - Hoàn thiện Mục 0, 4, 5, 7 (Handwriting Case `inv_01`, `trace_id = ae4fe4af90534d48`), Mục 8 trong `submission/report.md`, hoàn thiện bảng chung & mục cá nhân trong `TEAM.md`, và chạy QA checklist chốt bài (11/11 mục `submission/`, không còn mục trống, không `__pycache__`).
- Điều đã hiểu được:
  - Vai trò thiết yếu của hậu kiểm `enforce_consistency` trong việc biến đầu ra VLM không ổn định thành schema hợp lệ (ví dụ tự động xoá box khi model `ABSTAIN` ở `abs_occluded_invoice`) và lý do lỗi "đúng quyết định, sai bằng chứng" là rủi ro nguy hiểm nhất trong hệ thống Vision Agent.
  - Cách kiểm chứng trực quan bằng overlay (`GOLD` vs `PRED`) kết hợp đối chiếu `raw_response` trong `raw_traces.jsonl` để đánh giá trung thực ca chữ viết tay và không diễn giải quá mức trên cỡ mẫu nhỏ (`N = 3`).
- Khó khăn và cách xử lý:
  - Gặp lỗi `401 AuthenticationError` khi chạy `run_lab.py main` do `VLM_API_KEY` đổi sau khi Colab khởi động lại cell; đã cập nhật key mới từ Người 1 vào `.env` (gitignored) và biến môi trường, xác nhận `raw_traces.jsonl` không bị ảnh hưởng rồi chạy thành công `main`, `overlays` và `report`.
