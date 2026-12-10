# Báo cáo điểm yếu v0 · Nhóm VPTT

- **Nguồn:** `ket-qua/audit_log_r1.csv` (`42` dòng lỗi trên toàn bộ `4` phần việc `L1`–`L4`, tổng `265` cuboid tại bước `_T` và `264` cuboid chốt bản `v0`).
- **Tổng hợp `scripts/audit_report.py`:** `15` lỗi `nguon_loi=T` (`DTV: 7`, `PDT: 5`, `VTP: 2`, `NKT: 1`), `26` lỗi `nguon_loi=PL` (`L4: 13`, `L1: 6`, `L3: 6`, `L2: 1`), `1` lỗi `nguon_loi=K1` (`L3: 1` do `PDT` kéo lệch `z` trên `#5024`).

---

## Bảng 1 · Mã lỗi × tác giả (`audit_log_r1.csv`)

Bảng tách riêng **lỗi do tác giả tự phát sinh (`nguon_loi=T`, khớp `audit_report.py`)** và **tổng lỗi tồn tại trên gói của tác giả (`T + PL`)** quy về cùng đơn vị **số lỗi / 10 hộp** làm cơ sở đo cải thiện sang Vòng 2:

| Tác giả (Phần việc) | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng `T` (`audit_report.py`) | Tổng `T + PL` trên gói | Số hộp `_T` | Tỷ lệ `T+PL` / 10 hộp |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `VTP` (`L1`) | `0` | `1` *(+4 PL)* | `0` | `0` | `0` | `0` | `1` *(+2 PL)* | `0` | **`2`** | **`8`** | `62` | **`1.29`** |
| `DTV` (`L2`) | `1` | `0` | `1` | `0` | `0` | `1` | `4` *(+1 PL)* | `0` | **`7`** | **`8`** | `92` | **`0.87`** |
| `NKT` (`L3`) | `0` | `0` *(+4 PL)* | `0` | `0` | `1` | `0` | `0` *(+2 PL)* | `0` | **`1`** | **`7`** *(+1 K1)* | `52` | **`1.54`** *(8/52)* |
| `PDT` (`L4`) | `0` | `2` *(+5 PL)* | `2` | `0` | `0` | `0` *(+1 PL)* | `1` *(+7 PL)* | `0` | **`5`** | **`18`** | `59` | **`3.05`** |
| **Tổng cả nhóm** | **`1`** | **`3` *(+13 PL, +1 K1)*** | **`3`** | **`0`** | **`1`** | **`1` *(+1 PL)*** | **`6` *(+12 PL)*** | **`0`** | **`15`** | **`41` *(+1 K1 = 42)*** | **`265`** | **`1.58`** *(42/265)* |

---

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (`K1` bỏ, `K2` mới bắt)

| Người kiểm (`K1` Vòng 1) | Phần việc kiểm | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng bỏ lọt (`K1`) | Gây thêm (`nguon_loi=K1`) | Số hộp kiểm (`_T`) | Bỏ lọt + gây thêm / 10 hộp |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `DTV` | `L1` | `0` | `0` | `0` | `0` | `0` | `0` | `3` | `0` | **`3`** | `0` | `62` | **`0.48`** |
| `NKT` | `L2` | `0` | `0` | `1` | `0` | `0` | `0` | `2` | `0` | **`3`** | `0` | `92` | **`0.33`** |
| `PDT` | `L3` | `0` | `2` | `0` | `0` | `0` | `0` | `0` | `0` | **`2`** | **`1`** *(#5024 `E2`)* | `52` | **`0.58`** |
| `VTP` | `L4` | `0` | `1` | `0` | `0` | `0` | `0` | `4` | `0` | **`5`** | `0` | `59` | **`0.85`** |
| **Tổng `K1` cả nhóm** | `L1–L4` | **`0`** | **`3`** | **`1`** | **`0`** | **`0`** | **`0`** | **`9`** | **`0`** | **`13`** | **`1`** | **`265`** | **`0.53`** |

---

## Bảng 3 · Mỗi người một điểm yếu, một hành động và mục tiêu Vòng 2

Mọi thành viên dùng chung đơn vị **tổng lỗi trên gói mình phụ trách (`T + PL`, tính thêm `K1` nếu phát sinh trên gói) trên 10 hộp** để đối chiếu công bằng giữa Vòng 1 và Vòng 2:

| Thành viên | Điểm yếu (có số liệu Vòng 1) | Hành động đo được ở Vòng 2 | Chỉ số Vòng 1 | Mục tiêu Vòng 2 |
| --- | --- | --- | :---: | :---: |
| `VTP` (`L1`) | Sót `5/8` lỗi `E2` từ pre-label ở xe xa/vỉa hè (`#4079`, `#4085`, `#4104`, `#4124`, `#4136`) và bỏ lọt `5` lỗi (`4 E7`, `1 E2`) khi kiểm `L4` | Soi view Side/Front đối chiếu `ground_z` cục bộ và chạy cổng `checks.py` (`R_DAY`, `R_CENTER_OFFSET`) trên `L1` trước khi xuất `r2_L1_T.csv` | **`1.29`** lỗi / 10 hộp (`8/62` hộp `L1`) | **`≤ 0.45`** lỗi / 10 hộp (giảm `≥ 65%`) |
| `DTV` (`L2`) | Tự phát sinh `7` lỗi khi thêm hộp mới (`4 E7`, `1 E1` ngược đầu `#3081`, `1 E6` hộp ma `#3071`, `1 E3` Bus `#3076`) và bỏ lọt `3/3 E7` khi kiểm `L1` | Đối chiếu ảnh camera trước khi lưu hộp mới (`[DX-03]`) và chạy `R_CENTER_OFFSET` trước khi xuất `r2_L2_T.csv` | **`0.87`** lỗi / 10 hộp (`8/92` hộp `L2`) | **`≤ 0.30`** lỗi / 10 hộp (giảm `≥ 65%`, `0` `E1`/`E6`) |
| `NKT` (`L3`) | Để sót `6` lỗi `PL` (`4 E2`, `2 E7`) + `1 E5` (`#5053`) trên `L3` và bỏ lọt `3` ca (`2 E7`, `1 E3`) khi kiểm `L2` | Chạy cổng `checks.py` (`R_DAY`, `R_CENTER_OFFSET`) và quét lại dải `30–50 m` bằng camera trước khi xuất `r2_L3_T.csv` | **`1.54`** lỗi / 10 hộp (`8/52` hộp `L3`) | **`≤ 0.40`** lỗi / 10 hộp (giảm `≥ 74%`) |
| `PDT` (`L4`) | Để sót `13` lỗi `PL` + tự phát sinh `5` lỗi (`#4871` Truck cụt lơ lửng `+0.79 m`, `#4872`, `#4874`, `#4869`, `#4876`) trên `L4` (`3.05`/10 hộp) và gây thêm `1 E2` (`#5024`) khi kiểm `L3` | Áp dụng đầy đủ Bảng 4.3 + `ground_z` + cổng `checks.py` trên tất cả hộp trước khi xuất `r2_L4_T.csv` (xử lý dứt điểm cờ trước khi chuyền) | **`3.05`** lỗi / 10 hộp (`18/59` hộp `L4`) | **`≤ 0.80`** lỗi / 10 hộp (giảm `≥ 74%`) |

---

## Bảng 4 · Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi

| Mã lỗi | Số lần (`audit_log_r1.csv`) | Tỷ trọng | Quy tắc v0 liên quan | Mã đề xuất đổi quy tắc (`cr_form.csv`) | Trạng thái |
| :-: | :-: | :-: | --- | :-: | --- |
| `E7` | `18` | `42.9%` | `R-VPTT-06` (tâm khớp cụm điểm `≤ 0.30 m`) | `DX-02` | `da_duyet` |
| `E2` | `17` | `40.5%` | `R-VPTT-04` (chạm mặt đường `z_bottom`) | `DX-01` | `da_duyet` |
| `E3` / `E6` / `E1` / `E5` | `7` (`3 E3, 2 E6, 1 E1, 1 E5`) | `16.7%` | `R-VPTT-05` / `R-VPTT-02` (camera & `Bus` VF `w=2.90 m`) | `DX-03` | `da_duyet` |
| *(Cờ nhầm `E1`)* | `5` (`#4104`, `#3072`, ...) | *(ngoài audit lỗi thật)* | `R-VPTT-03` (ngưỡng `R_YAW_PCA` cạnh hộ lan / xe máy) | `DX-04` | `cho_duyet` *(chưa áp dụng)* |

---

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm tìm điểm nghẽn quy trình và cải thiện ở Vòng 2, **không dùng để xếp hạng thành viên**.
