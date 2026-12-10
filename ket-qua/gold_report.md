# Báo cáo Đối Chiếu Gold & Tổng Kết Lô · Day 24 · Nhóm VPTT

- **Nhóm:** `VPTT` (`K5 · L2`) · **Phạm vi khóa v1:** `24` frame (`SEED 2424`), `264` cuboid (`≤ 50 m`)
- **Manifest v1 khóa trước QC 5 (SHA256 tổng hợp):** `6907433b10241e4bfb94b39d95c0e2c30a07b6ac034b095836be2cea554ea62f`
  - `ket-qua/snapshots/r2_L1_K2.csv` (`62` cuboid · SHA256 `addac267f6f7898a...`)
  - `ket-qua/snapshots/r2_L2_K2.csv` (`91` cuboid · SHA256 `a33cc6d0e0b9b40a...`)
  - `ket-qua/snapshots/r2_L3_K2.csv` (`53` cuboid · SHA256 `2134b6b0c87e832a...`)
  - `ket-qua/snapshots/r2_L4_K2.csv` (`58` cuboid · SHA256 `e492107c80ec43b2...`)

---

## 1. Bảng đối chiếu Gold do Coach công bố (T8 · điền khi Coach mở bảng Gold)

> **Lưu ý quy định (`RULES.md` / `SUBMISSION.md`):** Nhãn Gold ẩn không lưu trên máy học viên và không commit lên fork Public. Bảng dưới giữ cấu trúc chuẩn để điền trực tiếp số liệu Coach chiếu ở mốc T8 (tính trên chính bộ snapshot khóa `v1` ở trên):

| Hạng mục đối chiếu Gold | Giá trị bảng Coach chiếu | Quy đổi Rubric (23 điểm) | Ghi chú |
| --- | :---: | :---: | --- |
| `F1` lớp `Car` (`233` hộp v1) | *(chờ bảng Coach)* | — | BEV-IoU `≥ 0.50` |
| `F1` lớp `Cyclist` (`15` hộp v1) | *(chờ bảng Coach)* | — | BEV-IoU `≥ 0.50` |
| `F1` lớp `Bus` (`9` hộp v1) | *(chờ bảng Coach)* | — | BEV-IoU `≥ 0.50` |
| `F1` lớp `Pedestrian` (`4` hộp v1) | *(chờ bảng Coach)* | — | BEV-IoU `≥ 0.50` |
| `F1` lớp `Truck` (`3` hộp v1) | *(chờ bảng Coach)* | — | BEV-IoU `≥ 0.50` |
| **`F1` có trọng số theo số hộp Gold** | *(chờ bảng Coach)* | `… / 15` *(tuyến tính `0.50 → 0.85`)* | Mục tiêu nhóm `≥ 0.85` |
| **Số ca ngược đầu (`E1 > 90°`)** | *(chờ bảng Coach)* | `… / 4` *(`0` ca = `4 đ`)* | Đã kiểm tra camera toàn bộ `Bus`/`Car`/`Cyclist` |
| **Sai số đáy trung bình & sai số kích thước** | *(chờ bảng Coach)* | `… / 4` *(`≤ 0.20 m` & `≤ 15%`)* | `0` cờ `E2`/`E3` thật còn sót trên bản `v1` |
| **Chuyển tiếp lượt (`T→K1`, `K1→K2`)** | *(chờ bảng Coach)* | Theo dõi quy trình | Đối chiếu `Bắt thật / Gây thêm / Bỏ lọt` |

---

## 2. Thống kê gói v1, chi phí sửa Pre-label (`r0 → v1`) và hiệu suất (§9.3)

### 2.1 Phân bố cự ly & chi phí sửa Pre-label (`scripts/prelabel.py cost`)

| Phần việc | `r0` (`PL`) | `v1` (`r2_K2`) | `≤ 30 m` / `30–50 m` | Giữ (`kept`) | Sửa (`edited`) | Xóa (`deleted`) | Thêm (`added`) | Chi phí sửa (`0.3X + T + 0.5S`) | Tiết kiệm vs vẽ tay |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `L1` | `60` | `62` | `42` / `20` | `50` | `6` | `4` | `6` | `10.2` | **`83.5%`** |
| `L2` | `79` | `91` | `64` / `27` | `46` | `28` | `5` | `17` | `32.5` | **`64.3%`** |
| `L3` | `49` | `53` | `32` / `21` | `35` | `12` | `2` | `6` | `12.6` | **`76.2%`** |
| `L4` | `54` | `58` | `38` / `20` | `31` | `17` | `6` | `10` | `20.3` | **`65.0%`** |
| **Tổng VPTT** | **`242`** | **`264`** | **`176` (`66.7%`) / `88` (`33.3%`)** | **`162`** | **`63`** | **`17`** | **`39`** | **`75.6`** *(vs `264`)* | **`71.4%`** |

### 2.2 Hiệu suất dây chuyền (§9.3)

- **Tổng thời gian gán và kiểm cả 2 vòng:** `45` phút Vòng 1 (`3 × 15′`) + `40` phút Vòng 2 (`3 × ~13′`) = **`85` phút** làm việc dây chuyền thực tế trên mỗi phần việc (tổng `85 × 4 = 340` phút-người cho `4` phần việc song song).
- **Năng suất chốt lô `v1`:** `264 × 60 / 85 =` **`186.4` cuboid/giờ** ở cấp độ nhóm (hoặc **`46.6` cuboid/giờ/người** tính theo `264 × 60 / 340`).

---

## 3. Ba nhận xét kỹ thuật có số liệu (căn cứ từ nhật ký & snapshot `r0 → v0 → v1`)

1. **Rủi ro còn sót sau bản khóa `v1` tập trung ở dải `30–50 m` và vật bị rặng cây che khuất:** Trong `264` cuboid `v1`, có `88` hộp (`33.3%`) nằm ở dải `30–50 m` và `1` ca trong mẫu QC 5 (`s04f34 #5053` / các hộp `> 45 m` chỉ có `5–15` điểm LiDAR) phải ước lượng biên chiều dài theo Bảng 4.3. Bên cạnh đó, `8` cờ `checks.py` còn giữ lại trên `v1` (`#4115`, `#4126`, `#3072`, `#3076`, `#3062`, `#4829`, `#4835`, `#4870`) đều nằm ở tình huống xe bị che sau rặng cây phân cách hoặc chỉ quét một mặt đứng sát cảm biến, là nhóm dễ xuất hiện `E7` nhẹ (`BEV-IoU ∈ [0.50, 0.70)`) khi so Gold.
2. **Lỗi do người kiểm gây thêm (`nguon_loi=K1`) xuất hiện khi chỉnh sửa hình học mà không kiểm tra lại trục `Z`:** Ở Vòng 1 phần `L3`, `K1` (`PDT`) trong lúc chỉnh sửa hộp `s02f10 #5024` (`Car`, `27.8 m`) đã vô tình kéo tâm `z` lên làm đáy hộp lơ lửng `+0.50 m` (`nguon_loi=K1`), buộc `K2` (`VTP`) phải bắt và hạ lại ở lượt 3. Sang Vòng 2, nhờ áp dụng quy trình chạy `checks.py` ngay trước khi lưu (`DX-01`), số ca gây thêm giảm từ `1/265` (`0.38%`) xuống **`0/264` (`0.0%`)** ở cả hai lượt kiểm.
3. **Đồng thuận giữ nguyên qua 3 lượt không đồng nghĩa với đúng chuẩn Gold:** Đối chiếu `r0` với bản khóa `v1` cho thấy có tới **`122 / 264` hộp (`46.2%`)** (`L1: 39`, `L2: 25`, `L3: 34`, `L4: 24`) được cả `T`, `K1` và `K2` giữ nguyên tọa độ từ pre-label PointPillars mà không có dòng nhật ký nào. Đồng thời ở Vòng 1, `16` lỗi `PL` ẩn trong những frame không có cờ ở lượt trước (như `s01f18 #5009` thiếu `occluded=1` chỉ phát hiện ở Vòng 2) cho thấy chỉ số đồng thuận giữa người gán cao không đảm bảo triệt tiêu lỗi kế thừa từ pre-label khi đối chiếu Gold.
