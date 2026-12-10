# Script Report · Day 24 · Nhóm VPTT

- **Script Lead:** `DTV` (Đinh Thành Vinh · `2A202603044`)
- **Tệp script:** `ket-qua/checks.py` (7 hàm `rule_*`, vượt yêu cầu tối thiểu 6 luật)
- **Trạng thái hiện tại:** Đã hoàn tất 7 luật, kiểm thử tổng hợp (`9/9` ca đạt) và chạy thử (dry-run) trên pre-label `r0_L1.csv` (60 cuboid) và `r0_L2.csv` (79 cuboid). Phần đánh giá `script_eval.py` cho Vòng 1 và Vòng 2 sẽ cập nhật ngay khi đủ các snapshot `_T`, `_K1`, `_K2` và `audit_log_r1.csv` / `audit_log_r2.csv` của cả 4 phần việc `L1`–`L4`.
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

## 4. Số liệu đánh giá Vòng 1 & Vòng 2 (`script_eval.py`) — Chờ dữ liệu nhóm

Sau khi đủ snapshot `_T`, `_K1`, `_K2` và nhật ký kiểm của cả 4 phần việc (`L1`–`L4`), chạy các lệnh sau ở thư mục gốc repo:

```powershell
# Đánh giá Vòng 1 (chạy trên r1_*_T.csv và r1_*_K1.csv)
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "D:\Data-VF\Data-VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json

# Kiểm tra các cờ khop_audit=0 bằng BEV trước khi kết luận cờ nhầm
python scripts/bev_viz.py ket-qua/flags_eval_r1.csv --snapshot ket-qua/snapshots/r1_L2_T.csv --data-vf "D:\Data-VF\Data-VF" --checks ket-qua/checks.py --out ket-qua/bev/r1_L2_T

# Đánh giá Vòng 2 (cổng QC, chạy trên r2_*_T.csv và r2_*_K1.csv)
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "D:\Data-VF\Data-VF" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json
```

### 4.1 Bảng tổng hợp Vòng 1 (`script_eval_r1.json` — chờ chạy)

| Chỉ số | Tử số / Mẫu số | Giá trị | Ghi chú (`null` nếu mẫu số = 0) |
| --- | --- | --- | --- |
| `audit_so_duoc` | — | *(chờ vòng 1)* | Số lỗi trong `audit_log_r1.csv` đối chiếu được ID trên `_T` / `_K1` |
| `audit_ngoai_mau` | — | *(chờ vòng 1)* | Ví dụ `E5` (không có `box_id`) hoặc hộp ngoài phạm vi `50 m` |
| `recall` | `khop / audit_so_duoc` | *(chờ vòng 1)* | `null` nếu `audit_so_duoc = 0` |
| `precision_toi_thieu` | `khop / co` | *(chờ vòng 1)* | Cận dưới; cần mở `bev_viz.py` cho cờ `khop_audit=0` |

### 4.2 Bảng theo mã lỗi và theo luật (`script_eval_r1.json` — chờ chạy)

| Mã lỗi / Luật | Audit (`n`) | Số cờ (`co`) | Khớp (`khop`) | Recall (`khop/audit`) | Precision tối thiểu (`khop/co`) | Giải thích khi `null` hoặc cờ nhầm |
| --- | :---: | :---: | :---: | :---: | :---: | --- |
| `E1` / `R_YAW_PCA` | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | |
| `E2` / `R_DAY` | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | |
| `E3` / `R_SIZE` | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | |
| `E6` / `R_PTS`, `R_OVERLAP`, `R_GROUND_ONLY` | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | |
| `E7` / `R_CENTER_OFFSET` | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | *(chờ)* | |

### 4.3 Tổng hợp Vòng 2 sau cổng QC (`script_eval_r2.json` — chờ chạy)

- Sẽ cập nhật bảng so sánh Vòng 1 vs Vòng 2, danh sách thay đổi luật theo `cr_form.csv` đã duyệt (nếu có Đơn A hoặc Đơn B ở phút 145), số cờ còn lại trước khi chuyền ở mỗi phần việc và lý do giữ lại.
