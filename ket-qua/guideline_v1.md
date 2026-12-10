# Guideline Gán Nhãn 3D Cuboid · v1 · Nhóm VPTT

- **Lớp / Bài:** AI20K K5 · L2 · Day 24 · **Phạm vi:** `Data-VF` (`≤ 50 m`, áp dụng cho **Vòng 2** theo lịch `schedule_r2.csv`)
- **Guideline Owner:** `NKT` (`Nguyễn Khánh Tùng · 2A202603144`) · **Nhóm:** `VPTT` (`VTP`, `DTV`, `NKT`, `PDT`)
- **Trạng thái đề xuất đổi quy tắc (`cr_form.csv`):** Đã áp dụng `DX-01`, `DX-02`, `DX-03` (`da_duyet`). Đề xuất `DX-04` (`cho_duyet`) **không** áp dụng ở Vòng 2; vẫn giữ quy tắc `R-VPTT-03` từ v0.

## 1. Năm lớp cố định & dải kích thước chuẩn (Bảng 4.3, `±15%` cho `R_SIZE`)

| Lớp (`class`) | Dài `l` (m) | Rộng `w` (m) | Cao `h` (m) | Tiêu chí nhận diện & thông số mặc định cập nhật ở v1 |
| --- | :---: | :---: | :---: | --- |
| `Car` | `3.8–5.3` | `1.7–2.1` | `1.4–2.1` | Xe con, hatchback, SUV, MPV |
| `Truck` | `2.0–16.0` | `1.5–2.6` | `0.8–4.1` | Bán tải thùng rời, xe tải, van thùng cao (`l ≥ 5.6 m` hoặc `h ≥ 2.4 m`) |
| `Bus` | `10.0–18.5` | `2.5–3.1` | `3.0–3.5` | Xe buýt / xe khách thân dài (`l ≥ 10.0 m`); Bus VF mặc định rộng `w = 2.90 m` `[DX-03]` |
| `Cyclist` | `1.6–3.5` | `0.5–1.5` | `1.4–2.0` | Một hộp bao cả người ngồi lái và xe đạp / xe máy / xe điện |
| `Pedestrian` | `0.3–0.9` | `0.3–0.9` | `0.9–1.95` | Người đi bộ (gồm cả người dắt xe không ngồi lên yên) |

## 2. Quy tắc đo được (v1) & Cổng QC Vòng 2

- **`[R-VPTT-01]` Che khuất (`occluded`):** Bật `occluded=1` khi vật bị che `≥ 15–20%` bề mặt thấy được trên camera/LiDAR. Nếu thấy rõ `≥ 2` cạnh/mặt, giữ nguyên kích thước theo Bảng 4.3.
- **`[R-VPTT-02]` Phạm vi & thưa điểm (`≤ 50 m`):** Yêu cầu `≥ 5` điểm LiDAR trong hộp hoặc nhìn thấy rõ trên camera; hộp `< 5` điểm không có vật thật trên camera phải xóa (`E6`). Quét đủ vùng `≤ 50 m` trên cả BEV và các góc camera để không bỏ sót vật lớn (`Bus`/`Truck`) hoặc xe xa (`E5`) `[DX-03]`.
- **`[R-VPTT-03]` Hướng đầu (`yaw`) *(giữ nguyên v0, chờ duyệt `DX-04`)*:** Mũi tên hướng về đầu vật theo camera (đèn pha/kính lái là đầu, đèn hậu là đuôi). Sai `> 90°` = `E1` (`nang`); lệch `30°–90°` = `E1` (`chinh`).
- **`[R-VPTT-04]` Đáy chạm mặt đường (`z_bottom`) *(cập nhật theo `DX-01`)*:** Khi gán hoặc sửa mọi cuboid ở mọi cự ly `≤ 50 m` (đặc biệt xe xa và người đi bộ trên vỉa hè/bục cao), tác giả và người kiểm **bắt buộc** soi view Side/Front đối chiếu `ground_z` cục bộ và chạy cổng `R_DAY` trước khi chuyền, đạt `|bottom - ground_z| ≤ 0.30 m` (`0` lỗi `E2` còn sót).
- **`[R-VPTT-05]` Ranh giới lớp & kích thước *(cập nhật theo `DX-03`)*:** Kích thước `(l, w, h)` thuộc Bảng 4.3 `±15%`. Khi gặp `Bus`/`Truck` hoặc cụm gần dải phân cách/bụi cây, **bắt buộc** đối chiếu ảnh camera tương ứng trước khi đặt/lưu hộp và dùng `w = 2.90 m` cho `Bus` VF chuẩn, đạt `0` ca `E1`/`E6` do vẽ nhầm lên bụi cây/lan can và `0` ca `E3`/`E5` bỏ sót `Bus`.
- **`[R-VPTT-06]` Tâm hộp & cổng `R_CENTER_OFFSET` *(cập nhật theo `DX-02`)*:** Khi căn tâm ở view Top (nhất là xe lớn, xe hai bánh và xe xa), người gán phải kiểm tra mật độ điểm tràn biên `u/v` và chạy `R_CENTER_OFFSET` trước khi chuyền, đạt tâm lệch `≤ 0.30 m` và `< 8%` điểm tràn ngoài (trừ ngoại lệ có bằng chứng vật bị khuất/nhiễu tường lân cận). Không để trùng `BEV-IoU > 0.30` hay hộp chỉ chứa nền (`E6`).
- **Quy trình Cổng QC (`checks.py`) ở Vòng 2:** Trước khi chuyền máy ở mọi lượt (`T → K1 → K2`), chạy `python ket-qua/checks.py <snapshot> --data-vf <DATA_VF>`. Phần việc còn cờ phải sửa dứt điểm hoặc ghi rõ lý do giữ lại (ngoại lệ hợp lệ) vào cột `ghi_chu` của `audit_log_r2.csv` (`co_bi_script_co = co/khong`).

## 3. Changelog `v0 → v1`

| Mã đề xuất đã duyệt | Rule ID | Nội dung thay đổi từ v0 sang v1 | Bằng chứng vòng 1 dẫn tới thay đổi |
| --- | --- | --- | --- |
| `DX-01` | `R-VPTT-04` | Bắt buộc soi view Side/Front đối chiếu `ground_z` cục bộ ở cả xe xa và vỉa hè/bục cao, kết hợp chạy cổng `R_DAY` trước khi chuyền (`\|bottom - ground_z\| ≤ 0.30 m`). | `E2` chiếm `17/42` dòng (`40.5%`) trong `audit_log_r1.csv` (`L1: 5`, `L3: 5`, `L4: 7`; `R_DAY` bắt `17/17` ca trên `script_eval_r1.json`). |
| `DX-02` | `R-VPTT-06` | Bắt buộc kiểm tra điểm tràn biên `u/v` ở view Top và chạy cổng `R_CENTER_OFFSET` trước khi chuyền (`≤ 0.30 m`, `< 8%` điểm tràn). | `E7` chiếm `18/42` dòng (`42.9%`) trong `audit_log_r1.csv` (`L1: 3`, `L2: 5`, `L3: 2`, `L4: 8`; `R_CENTER_OFFSET` bắt `17/18`). |
| `DX-03` | `R-VPTT-05` / `R-VPTT-02` | Bắt buộc đối chiếu ảnh camera trước khi lưu với xe dài (`Bus` VF mặc định `w = 2.90 m`) và cụm gần giải phân cách/bụi cây; quét đủ `Bus`/`Truck` `≤ 50 m`. | Vòng 1 có `1 E1` nặng (`#3081`), `2 E6` hộp ma bụi cây (`#3071`, `#4838`), `3 E3` (`#3076`, `#4872`, `#4874`), `1 E5` (`#5053`) và `3 Bus` bị PointPillars bỏ sót. |
| *(Chờ duyệt: `DX-04`)* | `R-VPTT-03` | **Chưa áp dụng:** đề xuất quy tắc ngoại lệ cho `R_YAW_PCA` khi xe đỗ sát hộ lan (`#4104`) hoặc xe máy ngồi thẳng (`#3072`) vẫn ở trạng thái `cho_duyet`. | Theo §8.4, giữ nguyên quy tắc `R-VPTT-03` của v0 trong Vòng 2 và kiểm camera thủ công khi có cờ `R_YAW_PCA`. |
