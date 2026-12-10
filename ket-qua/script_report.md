# Script Report · Day 24 · Nhóm VPTT

- **Script Lead:** `DTV` (Đinh Thành Vinh · `2A202603044`)
- **Tệp script:** `ket-qua/checks.py` (7 hàm `rule_*`, vượt yêu cầu tối thiểu 6 luật)
- **Trạng thái hiện tại:** Đã hoàn tất 7 luật, kiểm thử tổng hợp (`9/9` ca đạt), chạy thử trên `r0_L1.csv` / `r0_L2.csv`, và **hoàn thành đánh giá đầy đủ `script_eval.py` trên cả 2 vòng (`L1`–`L4`: 8 snapshot `_T`/`_K1` mỗi vòng)** kèm cổng QC Vòng 2.
- **Tuân thủ `RULES.md`:** Tài liệu này chỉ chứa số liệu, bảng và mô tả kỹ thuật; không chèn ảnh camera, ảnh chụp CVAT hay ảnh BEV.

---

## 1. Danh sách 7 luật kiểm tra trong `ket-qua/checks.py`

| STT | Tên hàm (`rule_*`) | Mã luật | Mã lỗi | Ngưỡng & logic kiểm tra | Cơ chế giảm báo nhầm (false-positive guard) |
| :---: | --- | --- | :---: | --- | --- |
| 1 | `rule_day` *(starter)* | `R_DAY` | `E2` | `abs(bottom - ground_z) > 0.30 m` (với `bottom = z - h/2`) | Chỉ chạy khi `ground_z(box)` tìm được tối thiểu 12 điểm nền quanh hộp (`p5` và dải `[ground - 0.10, ground + 0.15]`). |
| 2 | `rule_size` *(starter)* | `R_SIZE` | `E3` | Kích thước `(l, w, h)` nằm ngoài dải Bảng 4.3 `SIZES[cls]` nới `±15%` | Cho phép sai số `±15%` theo từng trục để tránh cờ hàng loạt xe cỡ nhỏ/lớn hợp lệ. |
| 3 | `rule_pts` *(starter)* | `R_PTS` | `E6` | Số điểm LiDAR trong hộp `< 5` điểm | Gợi ý kiểm tra ca thiếu điểm/hộp ma (`E6`), vẫn giữ ghi chú phân biệt với vật bị che khuất thật. |
| 4 | `rule_overlap` *(mới)* | `R_OVERLAP` | `E6` | Có hộp khác trong bán kính `20 m` chồng lấn dọc (`abs(Δz) < (h1 + h2)/2`) và `BEV-IoU > 0.30` | Kiểm tra cả chồng lấn theo trục `Z` và `BEV-IoU` đa giác xoay chính xác (Sutherland–Hodgman) để không báo nhầm xe đỗ sát nhau hoặc cầu vượt. |
| 5 | `rule_ground_only` *(mới)* | `R_GROUND_ONLY` | `E6` | Hộp có `≥ 5` điểm nhưng điểm trên mặt đất (`z > ground_z + 0.25`) có `< 3` điểm hoặc `< 15%` tổng điểm trong hộp | Yêu cầu biên độ `z` trong hộp (`p95 - p5 <= 0.45 m`) để không báo nhầm xe thật nằm ở đoạn đường dốc/bó vỉa nơi `ground_z` cục bộ bị kéo cao (đã kiểm chứng trên `s05f07 / id 3062`). |
| 6 | `rule_yaw_pca` *(mới)* | `R_YAW_PCA` | `E1` | Với vật thuôn (`cls != Pedestrian`, `l/w >= 1.5`), trục PCA chính XY của cụm điểm lệch khỏi `yaw` quá `30°` (theo trục `mod 180°`) | Lấy cụm điểm đẳng hướng bán kính `max(l, w)/2 + 0.25 m`, lọc `z ∈ (ground + 0.25, z_top]` và loại điểm nằm trong hộp lân cận; yêu cầu `n >= 25`, tỷ lệ trị riêng `λ1/λ2 >= 3.5` và độ trải dọc trục chính `p95 - p5 >= 0.55 * l` để tránh ca quét chữ L một cạnh. |
| 7 | `rule_center_offset` *(mới)* | `R_CENTER_OFFSET` | `E7` | Mở rộng vùng quanh hộp (`±0.7 m` dọc `l`, `±0.5 m` dọc `w`), loại điểm của hộp lân cận: nếu có `≥ 20` điểm trên nền, tỷ lệ điểm tràn ra ngoài hộp `≥ 8%` (`≥ 12%` cho `Pedestrian`) và tâm dải `[p5, p95]` lệch `> 0.35 m` (`> 0.30 m` cho `Pedestrian`) | Bắt buộc phải vừa có điểm thật tràn khỏi khung (`outside_ratio`) vừa có độ lệch tâm hình học để không báo nhầm xe chỉ bị thưa điểm một đầu (bóng râm LiDAR). |

---

## 2. Kết quả kiểm thử trên ca tự tạo (nằm ngoài số đo thực tế)

Theo hướng dẫn mục T4 (`ngay-24/lab-24.md`), toàn bộ 7 luật được kiểm thử đơn vị bằng tập dữ liệu điểm nhân tạo (`local/test_checks_custom.py`) trước khi đo trên dữ liệu VF thật. Các số đo dưới đây chỉ để chứng minh logic từng luật, **không tính vào recall/precision của lô dữ liệu thật**:

| Ca tự tạo | Điều kiện kiểm tra | Kết quả mong đợi | Kết quả thực tế | Trạng thái |
| --- | --- | --- | --- | :---: |
| `test_clean_car_passes_all_rules` | Xe `Car` `4.4 × 1.8 × 1.5 m`, 600 điểm, `yaw = 0.3 rad`, chạm nền `-1.7 m` | `[]` ở cả 7 luật | `[]` ở cả 7 luật | Đạt |
| `test_rule_day` | `z = -0.35` (lơ lửng `0.60 m`) vs `z = -0.95` | `["E2"]` vs `[]` | `["E2"]` vs `[]` | Đạt |
| `test_rule_size` | `l = 2.5 m` (ngoài dải `Car`) vs `l = 4.4 m` | `["E3"]` vs `[]` | `["E3"]` vs `[]` | Đạt |
| `test_rule_pts` | Hộp rỗng `0` điểm vs hộp `20` điểm | `["E6"]` vs `[]` | `["E6"]` vs `[]` | Đạt |
| `test_rule_overlap` | 2 hộp lệch tâm `0.4 × 0.2 m` (`BEV-IoU > 0.30`) vs hộp cách `10 m` | `["E6"]` vs `[]` | `["E6"]` vs `[]` | Đạt |
| `test_rule_ground_only` | Hộp `≥ 5` điểm chỉ chứa điểm mặt đất `-1.7 m` vs hộp xe thật `80` điểm | `["E6"]` vs `[]` | `["E6"]` vs `[]` | Đạt |
| `test_rule_yaw_pca` | Hộp `Car` lệch `yaw = 50°` vs `yaw = 0.05 rad` vs `Pedestrian` | `["E1"]` vs `[]` vs `[]` | `["E1"]` vs `[]` vs `[]` | Đạt |
| `test_rule_center_offset` | Hộp `Car` lệch `Δx = +0.60 m` vs hộp đúng tâm | `["E7"]` vs `[]` | `["E7"]` vs `[]` | Đạt |
| `test_script_eval_smoke` | Chạy `scripts/script_eval.py` với `r1_L1_T.csv` (`E1`) & `r1_L1_K1.csv` (`E7`) | `audit_so_duoc = 2`, `khop = 2`, `recall = 1.0` | `2/2`, `recall = 1.0` | Đạt |

---

## 3. Kết quả chạy thử (dry-run) trên pre-label `r0_L1.csv` và `r0_L2.csv`

Dữ liệu chạy trên LiDAR `Data-VF` trong phạm vi `<= 50 m` (tổng hợp trước khi các tác giả sửa nhãn vòng 1):

| Snapshot | Số frame | Số cuboid (`<= 50 m`) | Phân bố lớp | Tổng số cờ | Số hộp bị gắn cờ | Phân bố theo luật / mã lỗi |
| --- | :---: | :---: | --- | :---: | :---: | --- |
| `ket-qua/snapshots/r0_L1.csv` | 6 | 60 | `Car: 59`, `Pedestrian: 1` | 22 | 17 (`28.3%`) | `R_CENTER_OFFSET (E7): 12`, `R_DAY (E2): 9`, `R_YAW_PCA (E1): 1`, `R_GROUND_ONLY (E6): 0`, `R_OVERLAP (E6): 0`, `R_SIZE (E3): 0`, `R_PTS (E6): 0` |
| `ket-qua/snapshots/r0_L2.csv` *(CVAT Task `#27`)* | 6 | 79 | `Car: 79` | 36 | 30 (`38.0%`) | `R_CENTER_OFFSET (E7): 17`, `R_DAY (E2): 19`, `R_YAW_PCA (E1): 0`, `R_GROUND_ONLY (E6): 0`, `R_OVERLAP (E6): 0`, `R_SIZE (E3): 0`, `R_PTS (E6): 0` |

### Ghi chú kiểm chứng trực quan qua `scripts/bev_viz.py` (lưu cục bộ tại `ket-qua/bev/`, không commit)

1. **`s03f28 / id 4094` (`r0_L1.csv`) — Cờ đúng (`E2/R_DAY`, `E7/R_CENTER_OFFSET`):** Ảnh BEV và góc nhìn ngang cho thấy đáy hộp bị lơ lửng rõ rệt so với mặt đất (`mặt đất ≈ -1.72 m`) và lệch tâm so với cụm điểm chính (`u ≈ -2.5 m`).
2. **`s04f17 / id 4104` (`r0_L1.csv`) — Cờ đúng (`E2/R_DAY`, `E7/R_CENTER_OFFSET`) & ví dụ cờ nhầm (`E1/R_YAW_PCA`):** Ảnh BEV và góc nhìn ngang cho thấy đáy hộp lơ lửng (`mặt đất ≈ -2.01 m` so với đáy `-1.68 m`) là lỗi thật, nhưng cờ `R_YAW_PCA` vẫn kích hoạt sau khi thu hẹp bán kính xuống `max(l, w)/2 + 0.25 m` do dải hộ lan thẳng nằm sát cạnh xe (`x ≈ 7.2 m`, cách tâm hộp ~2,3 m) kéo lệch trục PCA. Ghi nhận đây là ví dụ cờ nhầm điển hình của `R_YAW_PCA` khi xe đỗ cạnh vật cản dài.
3. **`s05f07 / id 3062` (`r0_L2.csv`) — Tinh chỉnh `R_GROUND_ONLY` tránh báo nhầm đường dốc/bó vỉa:** Góc nhìn ngang cho thấy hộp `Car` (`158` điểm, cao `1.46 m` từ `-1.51 m` lên `-0.05 m`) thực chất đặt đúng trên mặt đường, nhưng do bờ đất/cây bên phải cao hơn nên `ground_z(box)` ước lượng `-0.47 m`, khiến tỉ lệ điểm trên `ground + 0.25` bị thấp. Việc bổ sung điều kiện `p95(z) - p5(z) <= 0.45 m` đã loại bỏ báo nhầm này cho `R_GROUND_ONLY`.
4. **`s02f53 / id 3015` (`r0_L2.csv`) — Tinh chỉnh bán kính `R_YAW_PCA`:** Ở bản nháp đầu (`r = max(l, w)/2 + 0.6 m`, `z_max = z_top + 0.4 m`), hộp này bị báo nhầm `R_YAW_PCA` (`30.3°`) do chỉ quét cụm đuôi xe cong kèm nhiễu ven đường; sau khi thu hẹp còn `max(l, w)/2 + 0.25 m` và `z <= z_top`, cờ nhiễu này đã được loại bỏ.

---

## 4. Số liệu đánh giá Vòng 1 & Vòng 2 (`script_eval.py` · đủ 4 phần việc `L1`–`L4`)

Chạy trên đủ `8` snapshot trước sửa (`r<round>_L1..L4_T.csv` cho lượt 2 và `r<round>_L1..L4_K1.csv` cho lượt 3):

```powershell
# Đánh giá Vòng 1 (chạy trên r1_*_T.csv và r1_*_K1.csv)
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "D:\Data-VF\Data-VF" --round 1 --flags-out local/flags_eval_r1.csv --out local/script_eval_r1.json

# Đánh giá Vòng 2 (cổng QC, chạy trên r2_*_T.csv và r2_*_K1.csv)
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "D:\Data-VF\Data-VF" --round 2 --flags-out local/flags_eval_r2.csv --out local/script_eval_r2.json
```

### 4.1 Bảng tổng hợp Vòng 1 (`script_eval_r1.json`)

| Chỉ số | Tử số / Mẫu số | Giá trị | Ghi chú (`null` nếu mẫu số = 0) |
| --- | :---: | :---: | --- |
| `audit_so_duoc` | — | **`41`** | `41/42` dòng trong `audit_log_r1.csv` đối chiếu được `(frame, box_id)` trên `_T` / `_K1` |
| `audit_ngoai_mau` | — | **`{"E5": 1}`** | `1` ca `E5` (`s04f34 #5053`) không có `box_id` trước khi thêm |
| `co` (tổng cờ duy nhất) | — | **`89`** | Tổng số `(snapshot, frame, id, ma_loi)` trên `8` snapshot Vòng 1 |
| `khop` (cờ trùng audit) | — | **`37`** | Số cờ khớp trực tiếp với lỗi người kiểm ghi |
| `recall` | `37 / 41` | **`0.902` (`90.2%`)** | Bắt được `100%` `E2` và `94.4%` `E7` |
| `precision_toi_thieu` | `37 / 89` | **`0.416` (`41.6%`)** | Cận dưới: nhiều cờ `khop_audit=0` là lỗi nhẹ còn tồn sang `K2`/V2 hoặc cờ nhầm rặng cây/hộ lan |

### 4.2 Bảng theo mã lỗi và theo luật · Vòng 1 (`script_eval_r1.json`)

| Mã lỗi / Luật | Audit (`n`) | Số cờ (`co`) | Khớp (`khop`) | Recall (`khop/audit`) | Precision tối thiểu (`khop/co`) | Giải thích khi `null` hoặc cờ nhầm |
| --- | :---: | :---: | :---: | :---: | :---: | --- |
| `E1` / `R_YAW_PCA` | `1` | `5` | `0` | **`0.000`** (`0/1`) | **`0.000`** (`0/5`) | `R_YAW_PCA` đo theo trục `mod 180°` nên không bắt được `E1` ngược `180°` (`#3081`), và báo nhầm khi xe đỗ sát hộ lan (`#4104`) hoặc xe máy ngồi thẳng (`#3072`) |
| `E2` / `R_DAY` | `17` | `32` | `17` | **`1.000`** (`17/17`) | **`0.531`** (`17/32`) | Cờ còn lại chủ yếu là xe sau dải cây cảnh (`#3062`, `#4115`, `#4126`, `#4829`, `#4835`) làm `ground_z` bắt nhầm ngọn cây |
| `E3` / `R_SIZE` | `3` | `2` | `2` | **`0.667`** (`2/3`) | **`1.000`** (`2/2`) | Bắt `100%` ca sai kích thước Bảng 4.3 (`#4872`, `#4874`); ca `#3076` (`Bus w=2.60 m`) nằm trong dải `2.5–3.1` nhưng hẹp hơn thân Bus VF `2.90 m` |
| `E6` / `R_PTS`, `R_GROUND_ONLY`, `R_OVERLAP` | `2` | `2` | `1` | **`0.500`** (`1/2`) | **`0.500`** (`1/2`) | `R_PTS` bắt chuẩn hộp ma `0` điểm `#4838` (`1/1`); `R_GROUND_ONLY` báo `1` ca trên `#3070` (`E7` lệch sang hàng rào), còn hộp ma `#3071` có `53` điểm bụi cây |
| `E7` / `R_CENTER_OFFSET` | `18` | `48` | `17` | **`0.944`** (`17/18`) | **`0.354`** (`17/48`) | Bắt `17/18` ca lệch tâm (`#3081` chỉ ghi mã chính `E1`); cờ `khop_audit=0` gồm ca chưa sửa ở V1 (`L1 #4097/#4099`) và `Truck` chỉ quét mặt ca-bin (`#3083`, `#4870`) |

### 4.3 Tổng hợp Vòng 2 sau cổng QC (`script_eval_r2.json`)

- **Áp dụng CR (`cr_form.csv`) & Cổng QC:** Vòng 2 áp dụng `DX-01`, `DX-02`, `DX-03` (`da_duyet`), giữ nguyên `R_YAW_PCA` do `DX-04` vẫn `cho_duyet`. Mọi phần việc đều chạy `checks.py` trước khi chuyền.
- **So sánh Vòng 1 → Vòng 2 (`script_eval_r1.json` vs `script_eval_r2.json`):**

| Chỉ số | Vòng 1 (`R1`) | Vòng 2 (`R2`) | Biến động & lý do |
| --- | :---: | :---: | --- |
| Tổng cờ trên `8` snapshot `_T`/`_K1` | `89` | **`17`** | **Giảm `80.9%`** nhờ tác giả sửa dứt điểm `E2`/`E3`/`E7` qua cổng QC trước khi chuyền |
| Lỗi audit đối chiếu được (`audit_so_duoc`) | `41` | **`8`** | **Giảm `80.5%`** (Vòng 2 chỉ còn `3 E7` nhẹ và `5 E8` thuộc tính `occluded`) |
| `recall` chung | `0.902` (`37/41`) | **`0.125`** (`1/8`) | `5/8` lỗi Vòng 2 là `E8` (`occluded`) không thuộc phạm vi LiDAR script; `2/3 E7` là tinh chỉnh nhẹ (`#3081`, `#5051`) |
| `precision_toi_thieu` chung | `0.416` (`37/89`) | **`0.059`** (`1/17`) | `16/17` cờ Vòng 2 là ngoại lệ hợp lệ đã xác minh qua BEV + camera |

- **Bảng chi tiết Vòng 2 theo mã lỗi (`script_eval_r2.json`):**

| Mã lỗi / Luật | Audit (`n`) | Số cờ (`co`) | Khớp (`khop`) | Recall | Precision tối thiểu | Giải thích `null` & lý do giữ cờ ngoại lệ |
| --- | :---: | :---: | :---: | :---: | :---: | --- |
| `E1` / `R_YAW_PCA` | `0` | `2` | `0` | **`null`** (`0/0`) | **`0.000`** (`0/2`) | `recall=null` vì Vòng 2 không có lỗi `E1` trong `audit_log_r2.csv`; `2` cờ đều là `#3072` (`Cyclist` ngồi thẳng trên `r2_L2_T` & `r2_L2_K1`, đã xác minh `cam08` đúng hướng) |
| `E2` / `R_DAY` | `0` | `10` | `0` | **`null`** (`0/0`) | **`0.000`** (`0/10`) | `recall=null` vì Vòng 2 đạt `0` lỗi `E2`; `10` cờ là `5` xe sau dải cây phân cách trên `_T` & `_K1` (`#4115`, `#4126`, `#3062`, `#4829`, `#4835`) làm `ground_z` bắt nhầm ngọn cây |
| `E7` / `R_CENTER_OFFSET` | `3` | `5` | `1` | **`0.333`** (`1/3`) | **`0.200`** (`1/5`) | Bắt chuẩn `#4128` (`s05f05` trên `r2_L1_T`); `4` cờ còn lại là mặt hông Bus sát cảm biến (`#3076`, 12.5k điểm) và mặt ca-bin Truck (`#4870`) trên `_T`/`_K1` |
| `E8` *(ngoài phạm vi LiDAR)* | `5` | `0` | `0` | **`0.000`** (`0/5`) | **`null`** (`0/0`) | `precision_toi_thieu=null` vì `checks.py` không có luật kiểm tra che khuất theo ảnh camera (`co=0`) |

- **Cờ tồn dư trên bản khóa `v1` (`r2_L1..L4_K2.csv`):** `r2_L3_K2.csv` đạt **`0` cờ**; `r2_L1_K2.csv` còn `2` cờ ngoại lệ rặng cây (`#4115`, `#4126`); `r2_L2_K2.csv` còn `3` cờ ngoại lệ đã kiểm chứng (`#3072`, `#3076`, `#3062`); `r2_L4_K2.csv` còn `3` cờ ngoại lệ đã kiểm chứng (`#4829`, `#4835`, `#4870`). Tất cả đều có lý do kỹ thuật và xác nhận hình ảnh camera hợp lệ.
