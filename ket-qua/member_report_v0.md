# Báo cáo điểm yếu v0 · Nhóm VPTT

- **Nguồn:** `ket-qua/audit_log_r1.csv` (`21` dòng lỗi trên các phần việc đã hoàn thành: `L1` đủ 3 lượt `62` cuboid; `L2` lượt 2 `K1` trên `92 → 91` cuboid; `L3` đủ 3 lượt `52 → 53` cuboid. Phần `L2` lượt 3 và toàn bộ `L4` đang chờ thành viên `PDT` bổ sung).
- **Tổng hợp `scripts/audit_report.py`:** `8` lỗi `nguon_loi=T` (`DTV: 5`, `VTP: 2`, `NKT: 1`), `12` lỗi `nguon_loi=PL` (`L1: 6`, `L3: 6`), `1` lỗi `nguon_loi=K1` (`L3: 1` do `VTP`? Không — trong `L3`, `K1=PDT` gây thêm `1` ca `E2` trên `#5024` và `K2=VTP` bắt lại).

---

## Bảng 1 · Mã lỗi × tác giả (`audit_log_r1.csv`)

Bảng dưới tách riêng **lỗi do tác giả tự phát sinh (`nguon_loi=T`)** và **tổng lỗi tìm thấy trên phần việc của tác giả gồm cả `PL` còn sót (`T + PL`)** để đối chiếu trực tiếp với `audit_report.py`:

| Tác giả (Phần việc) | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng `T` (`audit_report.py`) | Tổng `T + PL` trên gói | Số hộp gốc `_T` | Tỷ lệ lỗi `T+PL` / 10 hộp |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `VTP` (`L1`) | `0` | `1` *(+4 PL)* | `0` | `0` | `0` | `0` | `1` *(+2 PL)* | `0` | **`2`** | `8` | `62` | **`1.29`** |
| `DTV` (`L2` — mới qua `K1`) | `1` | `0` | `0` | `0` | `0` | `1` | `3` | `0` | **`5`** | `5` | `92` | **`0.54`** |
| `NKT` (`L3`) | `0` | `0` *(+5 PL)* | `0` | `0` | `1` | `0` | `0` *(+2 PL)* | `0` | **`1`** | `8` | `52` | **`1.54`** |
| `PDT` (`L4`) | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* |
| **Tổng đã ghi nhận** | **`1`** | **`1` *(+9 PL)*** | **`0`** | **`0`** | **`1`** | **`1`** | **`4` *(+4 PL)*** | **`0`** | **`8`** | **`21` *(gồm 1 K1 ở Bảng 2)*** | **`206`** | **`1.02`** |

*(Ghi chú: ở `L3`, `1` dòng `E2` khác trên `#5024` có `nguon_loi=K1` được thống kê vào cột `Gây thêm` của `PDT` ở Bảng 2).*

---

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (`K1` bỏ, `K2` mới bắt)

| Người kiểm (`K1` vòng 1) | Phần việc kiểm | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng bỏ lọt (`K1`) | Gây thêm (`nguon_loi=K1`) | Số hộp kiểm (`_T`) | Tỷ lệ bỏ lọt + gây thêm / 10 hộp |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `DTV` | `L1` | `0` | `0` | `0` | `0` | `0` | `0` | `3` | `0` | **`3`** | `0` | `62` | **`0.48`** |
| `NKT` | `L2` | *(chờ `L2 K2`)* | — | — | — | — | — | — | — | *(chờ `PDT`)* | *(chờ `PDT`)* | `92` | *(chờ `PDT`)* |
| `PDT` | `L3` | `0` | `2` | `0` | `0` | `0` | `0` | `0` | `0` | **`2`** | **`1`** *(#5024 `E2`)* | `52` | **`0.58`** |
| `VTP` | `L4` | *(chờ `L4`)* | — | — | — | — | — | — | — | *(chờ `PDT`)* | *(chờ `PDT`)* | *(chờ)* | *(chờ)* |

---

## Bảng 3 · Mỗi người một điểm yếu, một hành động và mục tiêu Vòng 2

Các chỉ số dưới đây chốt theo **cùng định nghĩa và đơn vị** (số lỗi / 10 hộp trên phần việc mình phụ trách) để đối chiếu công bằng giữa Vòng 1 và Vòng 2:

| Thành viên | Điểm yếu (có số liệu Vòng 1) | Hành động đo được ở Vòng 2 | Chỉ số Vòng 1 | Mục tiêu Vòng 2 |
| --- | --- | --- | :---: | :---: |
| `VTP` (`L1` tác giả / `L3` K1 v2) | Chưa hạ dứt điểm `E2` từ pre-label (`5/8` lỗi trên `L1`, chủ yếu ở xe xa/vỉa hè: `#4079`, `#4085`, `#4104`, `#4124`, `#4136`, tương đương `0.81` lỗi `E2`/10 hộp trên `62` hộp) | Soi view Side/Front đối chiếu `ground_z` cục bộ và chạy cổng `checks.py` (`R_DAY`) trên `L1` trước khi xuất `_T` | `1.29` lỗi `T+PL` / 10 hộp (`8/62` hộp `L1`) | `≤ 0.45` lỗi / 10 hộp (giảm `≥ 65%`, không quá `2–3` lỗi trên `L1`) |
| `DTV` (`L2` tác giả / `L1` K1 v1) | Bỏ lọt `3/3` ca lệch tâm `E7` khi làm `K1` trên `L1` (`#4077`, `#4132`, `#4098`, `0.48`/10 hộp) và tự phát sinh `5` lỗi mới (`3 E7`, `1 E6` hộp ma `#3071`, `1 E1` ngược đầu `#3081`, `0.54`/10 hộp trên `L2`) khi thêm hộp mới | Đối chiếu camera bắt buộc trước khi lưu hộp mới (đúng `[DX-03]`) và chạy `R_CENTER_OFFSET` trên mọi hộp trước khi chuyền `L2` | `0.54` lỗi tác giả / 10 hộp (`5/92` hộp `L2`) | `≤ 0.20` lỗi / 10 hộp (giảm `≥ 63%`, `0` ca `E1`/`E6` hộp ma) |
| `NKT` (`L3` tác giả / `L2` K1 v1) | Để sót `7` lỗi `PL` (`5 E2` trên `#5009, #5011, #5032, #5048` và `2 E7` trên `#5008, #5046`) + `1 E5` xe xa `45.6 m` (`#5053`) trên `L3` (`8/52` hộp = `1.54` lỗi / 10 hộp) | Chạy cổng `checks.py` (`R_DAY`, `R_CENTER_OFFSET`) trên toàn bộ `L3` và rà soát dải `30–50 m` bằng camera trước khi xuất `r2_L3_T.csv` | `1.54` lỗi `T+PL` / 10 hộp (`8/52` hộp `L3`) | `≤ 0.40` lỗi / 10 hộp (giảm `≥ 74%`, tối đa `2` lỗi trên `L3`) |
| `PDT` (`L3` K1 v1 / `L4` tác giả) | Khi làm `K1` trên `L3` đã bỏ lọt `2` lỗi `E2` (`#5011` trên bục cây, `#5048` `31.8 m`) và vô tình kéo lệch `z` gây thêm `1 E2` (`#5024`), tổng `3/52` hộp = `0.58` lỗi bỏ lọt + gây thêm / 10 hộp | Chạy `checks.py` trước khi lưu lượt kiểm và kiểm tra lại đáy `z` ngay sau mọi thao tác đổi kích thước/vị trí hộp | `0.58` lỗi (bỏ lọt + gây thêm) / 10 hộp (`3/52` hộp `L3`) | `≤ 0.19` lỗi / 10 hộp (`≤ 1` lỗi khi làm `K2` trên `L3` ở Vòng 2) |

---

## Bảng 4 · Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi

| Mã lỗi | Số lần (`audit_log_r1.csv`) | Tỷ trọng | Quy tắc v0 liên quan | Mã đề xuất đổi quy tắc (`cr_form.csv`) | Trạng thái |
| :-: | :-: | :-: | --- | :-: | --- |
| `E2` | `10` | `47.6%` | `R-VPTT-04` (chạm mặt đường `z_bottom`) | `DX-01` | `da_duyet` |
| `E7` | `8` | `38.1%` | `R-VPTT-06` (tâm khớp cụm điểm `≤ 0.30 m`) | `DX-02` | `da_duyet` |
| `E1` / `E5` / `E6` | `3` *(+`1 E4` sửa ở T)* | `14.3%` | `R-VPTT-05` / `R-VPTT-02` (camera & `Bus` VF `w=2.90 m`) | `DX-03` | `da_duyet` |
| *(Cờ nhầm `E1`)* | `2` (`#4104`, `#3072`) | *(ngoài audit lỗi thật)* | `R-VPTT-03` (ngưỡng `R_YAW_PCA` cạnh hộ lan / xe máy) | `DX-04` | `cho_duyet` *(chưa áp dụng)* |

---

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình gán/kiểm giữa hai vòng, **không dùng để xếp hạng thành viên**. Các số liệu Vòng 1 của `L2 K2` và `L4` sẽ được điền bổ sung ngay sau khi `PDT` hoàn tất và đẩy snapshot tương ứng.
