# -*- coding: utf-8 -*-
"""Chuyển CSV Epicollect (form-1__nhom-29.csv) -> data/thuc_dia.json cho web.
Dùng:  python tao_du_lieu_thuc_dia.py form-1__nhom-29.csv [vi_tri_dung.csv]

- Mẫu tiếp cận được tâm: lấy lat/long GPS làm tọa độ tâm mẫu.
- Mẫu KHÔNG tiếp cận được: tâm = vị trí đứng + góc phương vị + khoảng cách.
  Vị trí đứng không có trong CSV Epicollect, nên đọc từ file tùy chọn vi_tri_dung.csv
  với 3 cột:  ec5_uuid,lat,lon   (hoặc cột 'stt' = số thứ tự dòng trong form, bắt đầu từ 1).
"""
import csv, json, math, sys, os
R = 6371008.8
def diem_den(lat, lon, az, d):
    """Điểm đến từ (lat,lon) theo góc phương vị az (độ, từ Bắc, thuận chiều kim đồng hồ) và d (m)."""
    p1, l1, t, dl = map(math.radians, (lat, lon, az, d / R * 180 / math.pi))
    p2 = math.asin(math.sin(p1)*math.cos(dl) + math.cos(p1)*math.sin(dl)*math.cos(t))
    l2 = l1 + math.atan2(math.sin(t)*math.sin(dl)*math.cos(p1), math.cos(dl) - math.sin(p1)*math.sin(p2))
    return math.degrees(p2), (math.degrees(l2) + 540) % 360 - 180
BBOX = (107.05898, 10.848817, 107.19827, 10.997131)   # ranh xã Dầu Giây
def trong_ranh(lat, lon): return BBOX[0] <= lon <= BBOX[2] and BBOX[1] <= lat <= BBOX[3]
f = lambda s: float(s) if s not in ("", None) else None

src = sys.argv[1] if len(sys.argv) > 1 else "form-1__nhom-29.csv"
dung = {}
if len(sys.argv) > 2 and os.path.exists(sys.argv[2]):
    for r in csv.DictReader(open(sys.argv[2], encoding="utf-8-sig")):
        dung[(r.get("ec5_uuid") or r.get("stt") or "").strip()] = (float(r["lat"]), float(r["lon"]))
rows = list(csv.reader(open(src, encoding="utf-8-sig")))[1:]
out = []
for i, r in enumerate(rows, 1):
    g = lambda k: r[k].strip() if k < len(r) else ""
    # cột theo vị trí (tiêu đề CSV có thể bị mất dấu): 0 uuid,4 thời tiết,5 ngày,6 giờ,7 người,8 tiếp cận,9 lat,10 lon,11 sai số,
    # 15 phương vị,16 khoảng cách,17 kích thước,18 ảnh mẫu,19 cấp hạn,20 lớp phủ,21 loại cây,22 hiện trạng,23 ảnh mặt đường,24 ghi âm,25 ghi chú,26 đánh giá
    lat, lon, nguon, ly_do = f(g(9)), f(g(10)), "gps", None
    az, kc = f(g(15)), f(g(16))
    if lat is None:
        v = dung.get(g(0)) or dung.get(str(i))
        if v and az is not None and kc is not None:
            lat, lon = diem_den(v[0], v[1], az, kc); nguon = "suy_ra"
        else:
            ly_do = "Không tiếp cận tâm mẫu, chưa có tọa độ vị trí đứng"
    elif not trong_ranh(lat, lon):
        ly_do = "Tọa độ GPS nằm ngoài ranh xã Dầu Giây (%.5f, %.5f)" % (lat, lon); lat = lon = None
    out.append(dict(id=i, uuid=g(0), thoi_tiet=g(4), ngay=g(5), gio=g(6), nguoi=g(7), tiep_can=g(8),
        lat=None if lat is None else round(lat, 6), lon=None if lon is None else round(lon, 6), nguon=nguon if lat is not None else None,
        sai_so=f(g(11)), phuong_vi=az, khoang_cach=kc, kich_thuoc=f(g(17)), anh_mau=g(18), cap_han=int(f(g(19))) if g(19) else None,
        lop_phu=g(20), loai_cay=g(21), hien_trang=g(22), anh_duong=g(23), ghi_am=g(24), ghi_chu=g(25), danh_gia=g(26), ly_do=ly_do))
json.dump(out, open(os.path.join(os.path.dirname(__file__), "..", "data", "thuc_dia.json"), "w"), ensure_ascii=False)
print("Tổng", len(out), "| có tọa độ", sum(o["lat"] is not None for o in out), "| chưa định vị", sum(o["lat"] is None for o in out))
