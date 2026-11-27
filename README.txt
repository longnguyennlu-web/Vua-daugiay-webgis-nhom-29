BẢN ĐỒ HẠN HÁN XÃ DẦU GIÂY – PHIÊN BẢN 2
Chạy: bấm đúp "chay_web.bat"  (hoặc: python -m http.server 8000 rồi mở http://localhost:8000)
Không mở trực tiếp index.html. Cần Internet (thư viện, nền bản đồ, ảnh/ghi âm Epicollect).

Thanh công cụ bên phải: Về trung tâm | Các lớp bản đồ (mở/đóng bảng) | In bản đồ | Phóng to / Thu nhỏ | Toàn màn hình.
In bản đồ: chọn khổ giấy, hướng, định dạng (PNG/JPEG/PDF), DPI -> "Tạo bản in". Vùng in là khung nét đứt trên bản đồ.
Ảnh in lấy từ khung nhìn hiện tại: phóng to bản đồ trước khi in để ảnh nét hơn.

Cập nhật điểm thực địa:  python tools/tao_du_lieu_thuc_dia.py form-1__nhom-29.csv [vi_tri_dung.csv]
Cập nhật raster: thay data/<LỚP>/<năm>.tif (CLASS, CLASS_CHN, CLASS_CLN, TVDI, LST, NDVI) và data/thong_ke.json.
