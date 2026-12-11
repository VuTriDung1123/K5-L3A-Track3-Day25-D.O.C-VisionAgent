# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** TODO (khớp `group_name` trong `submission/group_info.json`)
- **Level/lớp:** TODO (ghi đúng mã level/lớp do coach công bố, áp dụng cả L3 và L4)
- **Link repo nhóm:** TODO

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | TODO | TODO | Infra & Sweep Lead | TODO |
| 2 | TODO | TODO | Data & Probe Lead | TODO |
| 3 | TODO | TODO | Core Pipeline Lead | TODO |
| 4 | TODO | TODO | Stress Test & QA Lead | TODO |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## KhongTienDuong-MSSV_N2_CAN_CAP_NHAT

- Vai trò: Data, Geometry & Probe Lead (Người 2)
- Phần đã làm (file / commit):
  - Hoàn thiện `src/lab25/geometry.py` (`iou`, `box_errors`, `prediction_errors`, `wilson_ci`) và `src/lab25/probe.py` (`convert_with`, `infer_convention`) đạt 13/13 test pass (commit `10d3639`).
  - Tạo 6 ảnh BYOD sạch PII (`probe/`: 3 ảnh, `abstention/`: 3 ảnh), chạy `prepare_images.py` xoá EXIF/GPS, cập nhật `submission/group_info.json` và gán nhãn `submission/gold.jsonl` (commits `59da6e2`, `0815dc7`).
  - Chạy Convention Probe (Thẻ bài Trace #1) trên endpoint Qwen3-VL-4B thật, hoàn thiện `submission/converter.py` theo quy ước đo được (`norm1000` / `xyxy`, mean IoU = 0.5176) và ghi `submission/convention_probe.json` + `submission/raw_traces.jsonl`.
  - Soạn Mục 1 (Dataset), Mục 2 (Convention Probe), Mục 5 (Correct Abstention) cho `submission/report.md` và rà soát PII/overlay.
- Điều đã hiểu được:
  - Tầm quan trọng của việc đo thực nghiệm quy ước toạ độ (scale × order) bằng Convention Probe thay vì đoán trước theo tài liệu, cũng như cách kiểm chứng lại box từ `raw_traces.jsonl` qua chuỗi hash.
  - Cách chuẩn hoá ảnh (`prepare_images.py`) trước khi gán nhãn để đồng bộ SHA-256 và tránh lệch toạ độ do EXIF rotation; ý nghĩa của khoảng tin cậy Wilson 95% trên mẫu nhỏ (N=3).
- Khó khăn và cách xử lý:
  - Phối hợp 3 người song song không làm gãy chuỗi hash `raw_traces.jsonl`: giải quyết bằng quy tắc sở hữu file riêng biệt và truyền lần lượt 4 lượt "Thẻ bài Trace".
  - Trên ảnh `probe_pod`, model khoanh cả phiếu giao hàng thay vì riêng khung chữ ký nên IoU cục bộ thấp hơn (`0.2538`), nhưng tổng mean IoU của giả thuyết `norm1000/xyxy` (`0.5176`) vẫn vượt trội gấp >3 lần giả thuyết đứng thứ hai (`0.1688`), đủ bằng chứng rõ ràng để chốt converter.
