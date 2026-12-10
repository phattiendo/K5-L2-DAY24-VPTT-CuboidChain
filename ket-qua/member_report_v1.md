# Báo cáo điểm yếu và cải thiện v1 · Nhóm VPTT

- **Nguồn:** `ket-qua/audit_log_r1.csv` (`42` dòng Vòng 1, `265 → 264` cuboid) & `ket-qua/audit_log_r2.csv` (`8` dòng Vòng 2, `264` cuboid).
- **Thay đổi lịch và quy tắc giữa hai vòng (`schedule_r2.csv`, `guideline_v1.md`):** Giữ nguyên tác giả (`T`) và 6 frame của từng phần việc, đảo chỗ `K1 ↔ K2` (`L1: VTP/NKT/DTV`, `L2: DTV/PDT/NKT`, `L3: NKT/VTP/PDT`, `L4: PDT/DTV/VTP`), áp dụng `DX-01`, `DX-02`, `DX-03` (`da_duyet`) và cổng QC `ket-qua/checks.py` trước khi chuyền mọi lượt.

---

## Bảng 1 · Mã lỗi × tác giả (`Vòng 1` vs `Vòng 2`)

| Tác giả (Phần việc) | Vòng 1 (`T` / tổng gói trên `_T`) | Vòng 2 (`T` / tổng gói trên `_T`) | Số hộp (`R1 → R2`) | Giải thích khác biệt |
| --- | :---: | :---: | :---: | --- |
| `VTP` (`L1`) | `2` / `8` trên `62` hộp (`1.29` / 10 hộp) | **`0` / `2` trên `62` hộp (`0.32` / 10 hộp)** | `62 → 62` | Giữ nguyên số hộp; cổng `checks.py` xử lý hết `E2`/`E7` thô ở `_T`, chỉ còn `1 E7` xa (`#4128`) & `1 E8` (`#4115`) |
| `DTV` (`L2`) | `7` / `8` trên `92` hộp (`0.87` / 10 hộp) | **`1` / `2` trên `91` hộp (`0.22` / 10 hộp)** | `92 → 91` *(-1 hộp ma `#3071`)* | Triệt tiêu `0 E1`, `0 E6`, `0 E3`; chỉ còn `1 E7` tinh chỉnh đuôi Bus `#3081` & `1 E8` (`#3062`) |
| `NKT` (`L3`) | `1` / `8` trên `52` hộp (`1.54` / 10 hộp) | **`1` / `2` trên `53` hộp (`0.38` / 10 hộp)** | `52 → 53` *(+1 xe `#5053`)* | `0` lỗi `E2` & `0` cờ `checks.py` ở `r2_L3_T`; chỉ còn `1 E8` (`#5009`) & `1 E7` Bus xa (`#5051`) |
| `PDT` (`L4`) | `5` / `18` trên `59` hộp (`3.05` / 10 hộp) | **`0` / `2` trên `58` hộp (`0.34` / 10 hộp)** | `59 → 58` *(-1 hộp ma `#4838`)* | Giảm mạnh từ `18 → 2` lỗi nhờ xử lý dứt điểm `E2`/`E3`/`E7` trước cổng QC; còn `2 E8` sau rặng cây |
| **Tổng cả nhóm** | **`15` / `42` (`1.58` / 10 hộp)** | **`2` / `8` (`0.30` / 10 hộp)** | **`265 → 264`** | **Tổng lỗi giảm `81.0%` (`42 → 8` dòng) trên cùng tập 24 frame** |

---

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (`Vòng 1` vs `Vòng 2`, đã đảo `K1 ↔ K2`)

Ở Vòng 2, mỗi thành viên kiểm cặp tác giả mới theo `schedule_r2.csv` (`K1` kiểm lượt 2, `K2` kiểm lượt 3), do đó số bỏ lọt ở Vòng 2 đo trên phần việc mới:

| Thành viên | `K1` Vòng 1 (phần việc) | Bỏ lọt + gây thêm R1 | `K1` Vòng 2 (phần việc mới) | Bỏ lọt + gây thêm R2 (`K1`) | Ghi nhận `K2` Vòng 2 |
| --- | :---: | :---: | :---: | :---: | --- |
| `DTV` | `L1` | `3` lọt + `0` thêm / `62` (`0.48`/10) | `L4` | `1` lọt (`E8` `#4829`) + `0` thêm / `58` (`0.17`/10) | `K2` trên `L1`: bắt `1/1` (`#4115`), `0` gây thêm |
| `NKT` | `L2` | `3` lọt + `0` thêm / `92` (`0.33`/10) | `L1` | `1` lọt (`E8` `#4115`) + `0` thêm / `62` (`0.16`/10) | `K2` trên `L2`: bắt `1/1` (`#3062`), `0` gây thêm |
| `PDT` | `L3` | `2` lọt + `1` thêm / `52` (`0.58`/10) | `L2` | `1` lọt (`E8` `#3062`) + `0` thêm / `91` (`0.11`/10) | `K2` trên `L3`: bắt `1/1` (`#5051`), `0` gây thêm |
| `VTP` | `L4` | `5` lọt + `0` thêm / `59` (`0.85`/10) | `L3` | `1` lọt (`E7` `#5051`) + `0` thêm / `53` (`0.19`/10) | `K2` trên `L4`: bắt `1/1` (`#4829`), `0` gây thêm |
| **Tổng nhóm** | `L1–L4` | **`13` lọt + `1` thêm (`0.53`/10)** | `L1–L4` *(đảo cặp)* | **`4` lọt + `0` thêm (`0.15`/10)** | **`0` ca gây thêm ở cả hai lượt Vòng 2** |

---

## Bảng 3 · Đánh giá mục tiêu cải thiện (`member_report_v0.md` → Vòng 2)

Áp dụng công thức `RUBRIC.md`: `Tỷ lệ đạt mục tiêu = clamp((R2 − R1) / (Mục tiêu − R1), 0, 1)` trên cùng đơn vị **tổng lỗi trên gói / 10 hộp**; điểm cải thiện nhóm = `7 × trung bình tỷ lệ`.

| Thành viên | Điểm yếu & Hành động (chốt trước Vòng 2) | Vòng 1 (`R1`) | Mục tiêu Vòng 2 | Kết quả Vòng 2 (`R2`) | Tỷ lệ đạt mục tiêu |
| --- | --- | :---: | :---: | :---: | :---: |
| `VTP` (`L1`) | `E2` sót ở xe xa/vỉa hè; soi Side/Front + chạy cổng `R_DAY`/`R_CENTER_OFFSET` | `1.29` / 10 hộp (`8/62`) | `0.45` / 10 hộp | **`0.32`** / 10 hộp (`2/62`) | **`1.00` (`100%`)** |
| `DTV` (`L2`) | Lỗi thêm mới (`E7`, `E1`, `E6`, `E3`); đối chiếu camera `[DX-03]` + `R_CENTER_OFFSET` | `0.87` / 10 hộp (`8/92`) | `0.30` / 10 hộp | **`0.22`** / 10 hộp (`2/91`) | **`1.00` (`100%`)** |
| `NKT` (`L3`) | Sót `PL` (`E2`, `E7`) + `E5` trên `L3`; chạy cổng `checks.py` + rà `30–50 m` | `1.54` / 10 hộp (`8/52`) | `0.40` / 10 hộp | **`0.38`** / 10 hộp (`2/53`) | **`1.00` (`100%`)** |
| `PDT` (`L4`) | Sót `13 PL` + `5` lỗi mới trên `L4`; chuẩn hóa Bảng 4.3 + `ground_z` + cổng QC | `3.05` / 10 hộp (`18/59`) | `0.80` / 10 hộp | **`0.34`** / 10 hộp (`2/58`) | **`1.00` (`100%`)** |
| **Điểm cải thiện nhóm** | **Trung bình `4` thành viên:** `(1.00 + 1.00 + 1.00 + 1.00) / 4 = 1.00` | `1.58` / 10 hộp | `≤ 0.49` / 10 hộp | **`0.30`** / 10 hộp | **`7.00 / 7.00` điểm** |

---

## Bảng 4 · Ba kết luận định lượng sau Vòng 2

1. **Cổng QC `checks.py` và `Guideline v1` cắt giảm `81.0%` tổng lỗi giữa hai vòng:** Tổng lỗi ghi nhận trong nhật ký giảm từ `42` dòng (`1.58` lỗi / 10 hộp trên `265` cuboid) ở Vòng 1 xuống còn `8` dòng (`0.30` lỗi / 10 hộp trên `264` cuboid) ở Vòng 2; lỗi đáy `E2` giảm từ `17` ca xuống `0` ca, lỗi kích thước `E3` và hộp ma `E6` giảm từ `5` ca xuống `0` ca, và số ca gây thêm (`nguon_loi=K1`) giảm từ `1` (`#5024`) xuống `0`.
2. **Độ phủ kiểm tra tự động chuyển dịch từ lỗi hình học thô sang lỗi thuộc tính tinh tế:** Ở Vòng 1, `checks.py` đạt `recall = 90.2%` (`37/41` ca có `box_id`, `precision_toi_thieu = 37/89 = 41.6%`). Sang Vòng 2, số cờ trước khi chuyền giảm `80.9%` (`89 → 17` cờ), trong đó `7/8` lỗi người kiểm tìm được là `E8` thiếu `occluded` (`5` ca) và `E7` tinh chỉnh nhẹ ngoài phạm vi cổng (`2` ca) — minh chứng `co_bi_script_co = khong` và vai trò không thể thay thế của lượt kiểm mắt + camera.
3. **Hiệu quả cải thiện đồng đều sau đảo vai `K1 ↔ K2`:** Cả 4 thành viên (`VTP`, `DTV`, `NKT`, `PDT`) đều đạt `100%` mục tiêu (`7.00/7.00` điểm theo công thức rubric), đồng thời tỷ lệ bỏ lọt qua lượt `K1` trên cặp tác giả mới giảm từ `13/265` (`0.49` / 10 hộp) xuống còn `4/264` (`0.15` / 10 hộp, giảm `69.4%`).

---

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm đo lường hiệu quả quy trình và cải thiện giữa hai vòng, **không dùng để xếp hạng thành viên**.
