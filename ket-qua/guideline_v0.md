# Guideline Gán Nhãn 3D Cuboid · v0 · Nhóm VPTT

- **Lớp / Bài:** AI20K K5 · L2 · Day 24 · **Phạm vi:** `Data-VF` (`≤ 50 m`, góc nhìn LiDAR + Camera)
- **Guideline Owner:** `NKT` (`Nguyễn Khánh Tùng · 2A202603144`) · **Nhóm:** `VPTT` (`VTP`, `DTV`, `NKT`, `PDT`)

## 1. Năm lớp cố định & dải kích thước chuẩn (Bảng 4.3, `±15%` cho `R_SIZE`)

| Lớp (`class`) | Dài `l` (m) | Rộng `w` (m) | Cao `h` (m) | Tiêu chí nhận diện nhanh trên LiDAR + Camera |
| --- | :---: | :---: | :---: | --- |
| `Car` | `3.8–5.3` | `1.7–2.1` | `1.4–2.1` | Xe con, hatchback, SUV, MPV gầm thấp/trung bình |
| `Truck` | `2.0–16.0` | `1.5–2.6` | `0.8–4.1` | Bán tải có thùng hàng rời, xe tải, van thùng cao (`l ≥ 5.6 m` hoặc `h ≥ 2.4 m`) |
| `Bus` | `10.0–18.5` | `2.5–3.1` | `3.0–3.5` | Xe buýt / xe khách thân dài nguyên khối (`l ≥ 10.0 m`, thân phẳng cao) |
| `Cyclist` | `1.6–3.5` | `0.5–1.5` | `1.4–2.0` | Một hộp bao cả người ngồi lái và xe đạp / xe máy / xe điện |
| `Pedestrian` | `0.3–0.9` | `0.3–0.9` | `0.9–1.95` | Người đi bộ (gồm cả người dắt xe không ngồi lên yên) |

## 2. Quy tắc đo được (Rule ID)

- **`[R-VPTT-01]` Che khuất (`occluded`):** Bật `occluded=1` khi vật bị che `≥ 15–20%` bề mặt thấy được trên camera/LiDAR. Nếu thấy rõ `≥ 2` cạnh/mặt, giữ nguyên kích thước theo Bảng 4.3 thay vì co hộp theo phần điểm nhìn thấy.
- **`[R-VPTT-02]` Phạm vi & thưa điểm:** Chỉ gán và kiểm vật có tâm trong bán kính `≤ 50 m`. Vật phải có `≥ 5` điểm LiDAR trong hộp hoặc nhìn thấy rõ thân/xe trên ảnh camera; hộp `< 5` điểm và không có vật thật trên camera phải xóa (`E6`).
- **`[R-VPTT-03]` Hướng đầu (`yaw`):** Mũi tên hướng về phía đầu vật, đối chiếu ảnh camera (đèn pha/kính lái là đầu, đèn hậu là đuôi; xe đỗ lấy theo đầu xe). Sai `> 90°` = ngược đầu (`E1` mức `nang`); lệch `30°–90°` = lệch hướng (`E1` mức `chinh`).
- **`[R-VPTT-04]` Đáy chạm mặt đường (`z_bottom`):** Ở view Side/Front, đáy hộp `z - h/2` phải chạm sát mặt đường cục bộ (`|bottom - ground_z| ≤ 0.30 m`). Hộp lơ lửng hoặc chìm quá `0.30 m` = `E2` (`chinh`).
- **`[R-VPTT-05]` Ranh giới lớp & kích thước:** Kích thước từng trục `(l, w, h)` nằm trong Bảng 4.3 nới `±15%` (vượt `15%` = `E3` `chinh`). Phân biệt ranh giới `Car / Truck / Bus` và `Pedestrian / Cyclist` theo mục 1 (`Pedestrian ↔ Cyclist` = `E4` `nang`, giữa các loại xe = `E4` `chinh`).
- **`[R-VPTT-06]` Tâm hộp, chồng lấn & hộp ma:** Tâm hộp khớp cụm điểm vật trên mặt đất (lệch tâm `> 0.30 m` theo mắt hoặc `> 0.35 m` kèm `≥ 8%` điểm tràn ra ngoài = `E7` `chinh`). Không để hai hộp chồng lấn `BEV-IoU > 0.30` cùng độ cao hoặc hộp chỉ chứa điểm mặt đường/tường/cây (`E6` `chinh`).

## 3. Mã lỗi thống nhất (`E1`–`E8`)

| Mã | Tên lỗi | Tiêu chí nhận ra khi kiểm | Mức mặc định |
| :-: | --- | --- | :-: |
| `E1` | Sai hướng | Yaw lệch `> 90°` (ngược đầu = `nang`) hoặc lệch `30°–90°` (`chinh`) | `nang` / `chinh` |
| `E2` | Sai đáy `z` | Đáy hộp lơ lửng hoặc chìm `> 0.30 m` so với `ground_z` | `chinh` |
| `E3` | Sai kích thước | `l`, `w` hoặc `h` lệch `> 15%` hoặc ngoài Bảng 4.3 `±15%` | `chinh` |
| `E4` | Sai lớp | Nhầm `Pedestrian ↔ Cyclist` (`nang`) hoặc `Car / Truck / Bus` (`chinh`) | `nang` / `chinh` |
| `E5` | Thiếu vật | Vật thật đủ điểm / thấy rõ trên camera trong `≤ 50 m` bị bỏ sót (`≤ 30 m` = `nang`, `> 30–50 m` = `chinh`) | `nang` / `chinh` |
| `E6` | Hộp ma / trùng | Hộp `< 5` điểm không có vật, chỉ chứa nền/cây/tường, hoặc trùng `BEV-IoU > 0.30` | `chinh` |
| `E7` | Lệch tâm | Tâm hộp lệch rõ cụm điểm (`> 0.30 m`) hoặc `BEV-IoU` với chuẩn trong `[0.50, 0.70)` | `chinh` |
| `E8` | Sai `occluded` | Bật/tắt `occluded` sai so với ngưỡng che khuất `15–20%` | `nhe` |
