# Báo cáo điểm yếu và cải thiện v1 · Nhóm VPTT

- **Nguồn:** `ket-qua/audit_log_r1.csv` (`21` dòng Vòng 1) & `ket-qua/audit_log_r2.csv` (`2` dòng Vòng 2 đã ghi nhận trên `L3`; các phần `L1`, `L2`, `L4` Vòng 2 đang chờ đồng đội bổ sung).
- **Thay đổi lịch và quy tắc giữa hai vòng (`schedule_r2.csv`, `guideline_v1.md`):** Giữ nguyên tác giả và 6 frame của từng phần việc, đảo chỗ `K1 ↔ K2` (`L1: VTP/NKT/DTV`, `L2: DTV/PDT/NKT`, `L3: NKT/VTP/PDT`, `L4: PDT/DTV/VTP`), áp dụng `DX-01`, `DX-02`, `DX-03` (`da_duyet`) và cổng QC `ket-qua/checks.py` trước khi chuyền mọi lượt.

---

## Bảng 1 · Mã lỗi × tác giả (`Vòng 1` vs `Vòng 2`)

| Tác giả (Phần việc) | Vòng 1 (`T` / `T+PL` trên số hộp `_T`) | Vòng 2 (`T` / `T+PL` trên số hộp `_T`) | Biến động số hộp (`_T`) | Giải thích khác biệt |
| --- | :---: | :---: | :---: | --- |
| `VTP` (`L1`) | `2` / `8` trên `62` hộp (`1.29` / 10 hộp) | *(chờ R2 `L1`)* | `62 → ...` | Chờ snapshot và audit R2 của `L1` |
| `DTV` (`L2`) | `5` / `5` trên `92` hộp (`0.54` / 10 hộp) | *(chờ R2 `L2`)* | `92 → ...` | Chờ `L2 K2` (R1) và bộ R2 của `L2` |
| `NKT` (`L3`) | `1` / `8` trên `52` hộp (`1.54` / 10 hộp) | **`1` / `2` trên `53` hộp (`0.38` / 10 hộp)** | `52 → 53` *(+1 xe `#5053`)* | Đã chạy cổng `checks.py` từ `r2_L3_T` (`0` cờ), còn `1 E8` (`PL`) & `1 E7` nhẹ (`#5051` ở `38.9 m`) |
| `PDT` (`L4`) | *(chờ R1 `L4`)* | *(chờ R2 `L4`)* | *(chờ)* | Chờ `PDT` đẩy snapshot & audit `L4` |

---

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (`Vòng 1` vs `Vòng 2`)

Ở Vòng 2, `schedule_r2.csv` đảo vai `K1 ↔ K2` nên cặp tác giả–người kiểm thay đổi theo đúng quy định (không kiểm lại cùng tác giả như lượt `K1` vòng 1):

| Thành viên | Vai kiểm Vòng 1 (`K1`) | Bỏ lọt + gây thêm Vòng 1 | Vai kiểm Vòng 2 (trên `L3` đã hoàn thành / đang chờ) | Bỏ lọt + gây thêm Vòng 2 |
| --- | :---: | :---: | :---: | :---: |
| `DTV` | `K1` phần `L1` | `3` bỏ lọt (`E7`) + `0` gây thêm / `62` hộp (`0.48` / 10 hộp) | `K2` phần `L1`, `K1` phần `L4` | *(chờ R2 `L1`, `L4`)* |
| `NKT` | `K1` phần `L2` | *(chờ `L2 K2` R1 từ `PDT`)* | `K1` phần `L1`, `K2` phần `L2` | *(chờ R2 `L1`, `L2`)* |
| `PDT` | `K1` phần `L3` | `2` bỏ lọt (`E2`) + `1` gây thêm (`E2` `#5024`) / `52` hộp (`0.58` / 10 hộp) | `K1` phần `L2`, **`K2` phần `L3`** | **`0` bỏ lọt + `0` gây thêm** *(bắt `1/1` lỗi `#5051 E7` trên `53` hộp = `0.00`/10 hộp)* |
| `VTP` | `K1` phần `L4` | *(chờ `L4`)* | **`K1` phần `L3`**, `K2` phần `L4` | **`1` bỏ lọt (`#5051 E7`) + `0` gây thêm** / `53` hộp (`0.19` / 10 hộp; bắt `1/1` `#5009 E8`) |

---

## Bảng 3 · Đánh giá mục tiêu cải thiện từng thành viên (`member_report_v0.md` → Vòng 2)

Công thức chuẩn theo `RUBRIC.md`: `Tỷ lệ đạt mục tiêu = clamp((R2 − R1) / (Mục tiêu − R1), 0, 1)`.

| Thành viên | Điểm yếu & Hành động (chốt trước Vòng 2) | Vòng 1 (`R1`) | Mục tiêu Vòng 2 | Kết quả Vòng 2 (`R2`) | Tỷ lệ đạt mục tiêu |
| --- | --- | :---: | :---: | :---: | :---: |
| `VTP` | `E2` còn sót trên `L1` (`5/8` ca); soi Side/Front + chạy cổng `R_DAY` trước xuất `_T` | `1.29` lỗi `T+PL` / 10 hộp (`8/62`) | `≤ 0.45` / 10 hộp | *(chờ R2 `L1`)* | *(chờ cập nhật)* |
| `DTV` | `E7` bỏ lọt ở `L1` & lỗi thêm mới ở `L2`; đối chiếu camera `[DX-03]` + `R_CENTER_OFFSET` | `0.54` lỗi `T` / 10 hộp (`5/92`) | `≤ 0.20` / 10 hộp | *(chờ R2 `L2`)* | *(chờ cập nhật)* |
| `NKT` | Sót `7` `PL` (`5 E2`, `2 E7`) + `1 E5` trên `L3`; chạy cổng `checks.py` + rà `30–50 m` trước xuất `r2_L3_T.csv` | **`1.54`** lỗi `T+PL` / 10 hộp (`8/52`) | **`0.40`** / 10 hộp | **`0.38`** lỗi `T+PL` / 10 hộp (`2/53`) | **`1.00` (`100%`)** |
| `PDT` | Bỏ lọt `2 E2` + gây thêm `1 E2` (`#5024`) khi kiểm `L3`; chạy `checks.py` + kiểm đáy `z` sau mọi chỉnh sửa | **`0.58`** lỗi (lọt + thêm) / 10 hộp (`3/52`) | **`0.19`** / 10 hộp | **`0.00`** lỗi / 10 hộp trên `L3` (`0/53`, bắt `1/1` `#5051`) | **`1.00` (`100%`)** |

---

## Bảng 4 · Kết luận định lượng (căn cứ số liệu Vòng 1 → Vòng 2)

1. **Hiệu quả của cổng QC (`checks.py`) và Guideline v1 trên phần việc `L3`:** Tỷ lệ lỗi toàn gói `L3` giảm **75.3%** từ `1.54` lỗi / 10 hộp (`8/52` hộp ở Vòng 1, trong đó `7` lỗi bị script cờ trên `r1_L3_T.csv`) xuống còn `0.38` lỗi / 10 hộp (`2/53` hộp ở Vòng 2, `0` cờ `R_DAY`/`R_CENTER_OFFSET` còn sót trên `r2_L3_T.csv`). Cả `NKT` (tác giả) và `PDT` (người kiểm `L3`) đều đạt **`1.00` (`100%`)** mục tiêu cải thiện đã chốt.
2. **Chi phí sửa pre-label trên `L3` (`scripts/prelabel.py cost`):** Từ `49` hộp `r0_L3.csv` lên `53` hộp chuẩn `r2_L3_K2.csv` (giữ `35`, sửa `12`, xóa `2`, thêm `6` hộp gồm `3 Bus` và `1 Car` bị PointPillars bỏ sót), tổng chi phí sửa là `12.6` so với `53` công vẽ tay (tiết kiệm **`76.2%`** công gán mới, `tiet_kiem = 0.762`).
3. **Giới hạn của kiểm tra tự động & vai trò kiểm bằng mắt (`Vòng 2`):** Toàn bộ `2/2` lỗi tìm thấy ở Vòng 2 trên `L3` (`s01f18 #5009` thiếu `occluded=1` khi bị cây che `>50%` và `s02f10 #5051` `Bus` lệch nhẹ `0.48 m` ở `38.9 m`) đều có `co_bi_script_co = khong`. Điều này chứng minh cổng script loại bỏ triệt để lỗi hình học thô (`E2`, `E3`, `E6` rỗng), nhưng vẫn cần lượt `K1`/`K2` đối chiếu camera và cụm điểm xa để khép kín chất lượng trước `QC 5`.

---

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm đo lường hiệu quả quy trình và cải thiện giữa hai vòng, **không dùng để xếp hạng thành viên**. Các dòng đang chờ của `L1`, `L2`, `L4` sẽ được cập nhật đầy đủ trước mốc `QC 5`.
