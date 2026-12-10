# Session · Day 24 · Dây chuyền cuboid

- **Mã nhóm:** `VPTT`
- **Lớp:** `K5 · L2`
- **URL fork Public:** `https://github.com/phattiendo/K5-L2-DAY24-VPTT-CuboidChain`
- **SEED chia frame:** `2424` (rút ngẫu nhiên phân tầng trên 5 sequence của `Data-VF`: 5 frame/sequence cho `s01`–`s04`, 4 frame cho `s05`, tổng 24 frame duy nhất; trộn cố định bằng `random.Random(2424)` và chia đều 6 frame/thành viên)
- **SHA256 danh sách frame (`local/frames.txt`):** `99ccbeb312fe5ce950bf5e53813958eda4bd617cae8d9b391aee5ff9b88d8b05`
- **Cấu hình PointPillars chung (T2):** `best_config.json` từ Day 14 (`score_thr=0.6`, `thr_cyc=0.9`, `min_points=0`, `passes=4`, `range_m=50.0`, `ground_mode=fixed`, `size_pad_m=0.1`, chi phí sửa thấp nhất 14,1 trong sweep Day 14)

---

## 1. Thành viên và vai phụ trách cố định

| STT | Bí danh | MSSV | Họ và tên | Vai phụ trách cố định | Sản phẩm đầu ra chính (`ket-qua/`) |
| :---: | --- | --- | --- | --- | --- |
| 1 | `VTP` | `2A202603130` | Võ Tiến Phát | **Audit Lead** (gom audit & snapshot) | `session.md`, `schedule.csv`, `schedule_r2.csv`, `snapshots/`, `audit_log_r1.csv`, `audit_log_r2.csv`, soát `labkit` |
| 2 | `DTV` | `2A202603044` | Đinh Thành Vinh | **Script Lead** (kiêm điều phối) | `checks.py` (≥ 6 luật `rule_*`), `script_eval.py`, `bev_viz.py`, `script_report.md` |
| 3 | `NKT` | `2A202603144` | Nguyễn Khánh Tùng | **Guideline Owner** | `guideline_v0.md`, `cr_form.csv`, `guideline_v1.md`, `member_report_v0.md`, `member_report_v1.md` |
| 4 | `PDT` | `2A202603182` | Phạm Đức Thọ | **QA Lead** (nghiệm thu QC 5) | `qc5.csv`, `qc5-frames.csv`, `decision.md` / `qc5.pdf`, `gold_report.md`, `present.pdf` |

---

## 2. Lịch chuyền Vòng 1 (`ket-qua/schedule.csv`)

Lệnh tạo: `python scripts/session.py local/frames.txt VTP DTV NKT PDT --out ket-qua/schedule.csv`

| Phần việc | 6 Frame được giao | T (Tác giả) | K1 (Lượt 2) | K2 (Lượt 3) | Task CVAT (máy tác giả) | Pre-label (`r0`) |
| --- | --- | :---: | :---: | :---: | --- | --- |
| `L1` | `s03f39 s01f32 s03f28 s01f25 s04f17 s05f05` | `VTP` | `DTV` | `NKT` | `#48` (`D14-DAY24-VPTT-L1-A`, Job `#47`) | 60 cuboid → `snapshots/r0_L1.csv` |
| `L2` | `s02f53 s01f00 s04f25 s04f30 s02f01 s05f07` | `DTV` | `NKT` | `PDT` | `#27` (`D14-DAY24-VPTT-L2-A`, Job `#27`) | 79 cuboid → `snapshots/r0_L2.csv` |
| `L3` | `s02f10 s01f18 s01f50 s03f30 s04f34 s02f29` | `NKT` | `PDT` | `VTP` | `Local PointPillars + CVAT 3D` *(đã xuất đủ R1/R2)* | 49 cuboid → `snapshots/r0_L3.csv` |
| `L4` | `s03f52 s02f05 s05f03 s03f54 s04f50 s05f04` | `PDT` | `VTP` | `DTV` | `#34` (`D14-DAY24-VPTT-L4-A`) | 54 cuboid → `snapshots/r0_L4.csv` |

---

## 3. Lịch chuyền Vòng 2 (`ket-qua/schedule_r2.csv`)

Lệnh tạo: `python scripts/session.py local/frames.txt VTP DTV NKT PDT --round 2 --out ket-qua/schedule_r2.csv`

Giữ nguyên tác giả (`T`) và 6 frame của từng phần việc, đảo chỗ `K1` và `K2` để mỗi người kiểm chéo cặp tác giả mới trước khi `K2` kiểm lại:

| Phần việc | 6 Frame được giao | T (Tác giả) | K1 vòng 2 | K2 vòng 2 |
| --- | --- | :---: | :---: | :---: |
| `L1` | `s03f39 s01f32 s03f28 s01f25 s04f17 s05f05` | `VTP` | `NKT` | `DTV` |
| `L2` | `s02f53 s01f00 s04f25 s04f30 s02f01 s05f07` | `DTV` | `PDT` | `NKT` |
| `L3` | `s02f10 s01f18 s01f50 s03f30 s04f34 s02f29` | `NKT` | `VTP` | `PDT` |
| `L4` | `s03f52 s02f05 s05f03 s03f54 s04f50 s05f04` | `PDT` | `DTV` | `VTP` |

---

## 4. Nhật ký thay đổi lịch / yêu cầu vòng 2

- **Đổi lịch vòng 2:** Đã tạo sẵn `ket-qua/schedule_r2.csv` khớp nguyên tắc đổi `K1 ↔ K2`, cùng SHA256 `99ccbeb312fe5ce950bf5e53813958eda4bd617cae8d9b391aee5ff9b88d8b05`.
- **Cập nhật Guideline & Đề xuất đổi quy tắc (`NKT`):** Đã hoàn tất `guideline_v0.md`, `cr_form.csv` (`DX-01`, `DX-02`, `DX-03` ở trạng thái `da_duyet`; `DX-04` giữ `cho_duyet` không áp dụng ở Vòng 2), `guideline_v1.md`, `member_report_v0.md` và `member_report_v1.md`.
- **Tiến độ snapshot & audit (`VPTT`):** Đã hoàn tất trọn bộ `28` snapshot (`r0_L1..L4`, `R1` `T/K1/K2`, `R2` `T/K1/K2`) và hai vòng nhật ký kiểm (`audit_log_r1.csv`: `42` dòng; `audit_log_r2.csv`: `8` dòng).
- **Đánh giá Script & Nghiệm thu (`VPTT`):** Đã hoàn thiện `script_report.md` (Vòng 1 `recall=90.2%`, Vòng 2 giảm `80.9%` cờ), `member_report_v0.md` & `member_report_v1.md` (`4/4` thành viên đạt `100%` mục tiêu, `7.00/7.00` điểm), Phiếu **QC 5 (`Release`, `0/64` lỗi chính, `8/8` frame quét)** trong `qc5.csv`, `qc5-frames.csv`, `decision.md`, `gold_report.md` (khóa manifest v1 SHA256 `6907433b...`), và `present.pdf` đủ 5 slide.
- **Đơn đổi yêu cầu từ Coach (phút 145):** *(Hiện `guideline_v1.md` áp dụng `DX-01..DX-03` đã duyệt và cổng `checks.py`; `DX-04` giữ trạng thái `cho_duyet`).*
