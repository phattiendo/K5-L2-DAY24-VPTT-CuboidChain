# TEAM · Day 24

- Mã nhóm: **VPTT**
- Lớp: **K5 · L2**
- URL fork public: `https://github.com/phattiendo/K5-L2-DAY24-VPTT-CuboidChain`

## Danh sách thành viên

| Bí danh | MSSV | Họ và tên | GitHub | Email |
| --- | --- | --- | --- | --- |
| `VTP` | `2A202603130` | Võ Tiến Phát | `@phattiendo` | `phatvokingkiller@gmail.com` |
| `DTV` | `2A202603044` | Đinh Thành Vinh | `@vdprogramm` | `dinhthanhvinhnb205@gmail.com` |
| `NKT` | `2A202603144` | Nguyễn Khánh Tùng | `@sfpcshch` | `63391861+sfpcshch@users.noreply.github.com` |
| `PDT` | `2A202603182` | Phạm Đức Thọ | `@thophamxt-bit` | `thophamxt@gmail.com` |

## Lịch chuyền T → K1 → K2 (khớp `scripts/session.py local/frames.txt VTP DTV NKT PDT`)

Dùng bí danh hoặc mã vai. Điền lịch theo từng vòng. T là tác giả (6 frame/người trên máy tác giả), K1 và K2 là hai người kiểm khác nhau; vòng 2 giữ nguyên T và frame, đảo chỗ K1/K2.

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 | `VTP` | `DTV` | `NKT` | `NKT` | `DTV` |
| L2 | `DTV` | `NKT` | `PDT` | `PDT` | `NKT` |
| L3 | `NKT` | `PDT` | `VTP` | `VTP` | `PDT` |
| L4 | `PDT` | `VTP` | `DTV` | `DTV` | `VTP` |

## Phân công trách nhiệm nhóm

| Trách nhiệm | Thành viên | Sản phẩm đầu ra chính (`ket-qua/`) |
| --- | --- | --- |
| Guideline và mã lỗi | `NKT` · Nguyễn Khánh Tùng | `guideline_v0.md`, `cr_form.csv`, `guideline_v1.md`, tổng hợp `member_report_v0.md` & `member_report_v1.md` |
| Gom audit và snapshot | `VTP` · Võ Tiến Phát | `session.md`, `schedule.csv`, `schedule_r2.csv`, `snapshots/` (`r0`, `r1`, `r2`), `audit_log_r1.csv`, `audit_log_r2.csv`, soát `python -m labkit` |
| Sprint script | `DTV` · Đinh Thành Vinh | `checks.py` (≥ 6 luật `rule_*`), chạy `script_eval.py` & `bev_viz.py`, `script_report.md` |
| Nghiệm thu QC 5 | `PDT` · Phạm Đức Thọ | `qc5.csv` (≥ 60 cuboid toàn nhóm), `qc5-frames.csv`, `decision.md` / `qc5.pdf`, `gold_report.md`, ghép `present.pdf` (đủ 5 slide) |

Mỗi người ghi một việc đã làm và một thay đổi sẽ thử ở vòng 2. Đưa phần tự đánh giá và số liệu vào báo cáo riêng của nhóm (`ket-qua/member_report_v0.md`, `ket-qua/member_report_v1.md`).
