# Phiếu Quyết Định Nghiệm Thu QC 5 · Nhóm VPTT

- **Mã lô & nhóm:** `LOT-DAY24-VPTT` · Nhóm **VPTT** (`K5 · L2`)
- **Phiên bản Guideline:** `v1` (`ket-qua/guideline_v1.md`, đã tích hợp `DX-01`, `DX-02`, `DX-03`)
- **Manifest khóa v1 (SHA256):** `6907433b10241e4bfb94b39d95c0e2c30a07b6ac034b095836be2cea554ea62f`
  - `r2_L1_K2.csv` (`62` hộp): `addac267f6f7898a...`
  - `r2_L2_K2.csv` (`91` hộp): `a33cc6d0e0b9b40a...`
  - `r2_L3_K2.csv` (`53` hộp): `2134b6b0c87e832a...`
  - `r2_L4_K2.csv` (`58` hộp): `e492107c80ec43b2...`
- **Tổng số frame & cuboid trong lô v1:** `24` frame (`L1`–`L4`), `264` cuboid (`≤ 50 m`), rút mẫu phân tầng cố định với `seed = 242405`.
- **Người ký & thời điểm:** `PDT` (Phạm Đức Thọ · QA Lead) · `2026-12-10T21:25+07:00`

---

## 1. Tổng hợp đầu vào Phiếu QC 5 (`qc5.csv` & `qc5-frames.csv`)

| Mục trên Phiếu QC 5 (`docs/qc5.html`) | Giá trị | Ngưỡng đạt (`Release`) | Trạng thái |
| --- | :---: | :---: | :---: |
| Đã đối chiếu đúng phiên bản v1 và phạm vi `≤ 50 m`? | `Đã đối chiếu` | `yes` | Đạt |
| Số cuboid duy nhất đã kiểm (`qc5.csv`) | **`64`** | `≥ 60` | Đạt |
| Số cuboid ở phần việc ít mẫu nhất (`L1/L2/L3/L4`) | **`16`** (`16/16/16/16`) | `≥ 10` | Đạt |
| Số cuboid trong frame bẫy (`s04f17`, `s01f00`, `s02f10`, `s03f54`) | **`26`** | `≥ 6` | Đạt |
| Độ phủ lớp `Truck`/`Bus` & dải `30–50 m` | **`8`** `Truck/Bus` (`6 Bus, 2 Truck`), **`28`** hộp `30–50 m` | `Có đủ` | Đạt |
| Lỗi nặng (`nang`) trong mẫu cuboid | **`0`** | `0` | Đạt |
| Lỗi chính (`chinh`) trong mẫu cuboid | **`0 / 64` (`0,0%`)** | `≤ 5%` | Đạt |
| Lỗi nhẹ (`nhe`) trong mẫu cuboid | **`1 / 64`** (`E8` ghi nhận biên xe xa `>45 m`) | Theo dõi | Đạt |
| Số cuboid chờ phân xử (`ambiguous_pending=yes`) | **`0`** | `0` | Đạt |
| Danh sách frame dự kiến quét / đã quét (`qc5-frames.csv`) | **`8 / 8`** (`2` frame/phần việc, cả thưa & dày) | Đủ `100%` & `≥ 1`/phần | Đạt |
| Phát hiện `E5` nặng (`≤ 30 m`) hoặc `E5` chính (`30–50 m`) | **`0`** frame có `E5` (`0` nặng, `0` chính, `0` chờ phân xử) | `0` `E5` nặng, `0` chờ | Đạt |
| Hai CSV khớp phạm vi, không trùng, có bằng chứng theo luật? | `Có` | `yes` | Đạt |

---

## 2. Kết luận quyết định (`docs/qc5.html`)

- **Quyết định lô:** **`RELEASE`**
- **Thông báo tính từ `qc5.html`:** `Release · Đủ mẫu và độ phủ, không có lỗi nặng hoặc ca chờ, tỷ lệ lỗi chính trong mẫu ≤5%. Lỗi chính trong mẫu: 0/64 (0%) (khoảng tin cậy Wilson 95%: 0,0–5,7%). Frame có E5 xác minh: 0/8 frame đã quét.`
- **Ghi chú thống kê & rủi ro tồn dư:** Với cỡ mẫu `64` hộp và `0` lỗi chính quan sát được, khoảng tin cậy Wilson 95% vẫn cho phép tỷ lệ lỗi chính thực tế nằm trong `0,0–5,7%`. Các cờ `checks.py` còn giữ lại trên bản khóa `v1` (`8` cờ trên `264` hộp: `2` ở `L1`, `3` ở `L2`, `0` ở `L3`, `3` ở `L4`) đều là ngoại lệ đã kiểm chứng qua camera/BEV (xe sau rặng cây phân cách, xe máy ngồi thẳng, mặt ca-bin `Truck`, thành hông `Bus` sát cảm biến) và không phải lỗi hình học thật.
