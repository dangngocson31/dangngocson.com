# dangngocson.com

Trang tĩnh, không cần máy chủ hay bước build.

- `ung-dung/`: trang Phố Ứng Dụng (dangngocson.com/ung-dung/)
- `index.html`: tạm chuyển sang `ung-dung/`; sau này thay bằng blog
- `404.html`, `robots.txt`, `sitemap.xml`

## Đưa lên mạng bằng GitHub Pages
1. Settings > Pages > Source: Deploy from a branch > `main`, thư mục `/ (root)`.
2. Mở địa chỉ tạm `https://dangngocson31.github.io/dangngocson.com/`, thấy trang chạy mới làm tiếp.
3. Khi tên miền đã có hiệu lực: Settings > Pages > Custom domain, nhập `dangngocson.com`, bấm Save. Làm bước này trước khi sửa DNS.
4. Tại nơi quản lý DNS của tên miền, xóa các bản ghi A, AAAA, CNAME mặc định của `@` và `www`, rồi thêm:
   - A cho `@`: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
   - CNAME cho `www`: dangngocson31.github.io
5. Chờ GitHub kiểm tra DNS xong, bật Enforce HTTPS.

Không dùng bản ghi `*`.

## Thêm ứng dụng
Trong `ung-dung/index.html`: thêm một khối `<a class="nha">` ở dãy phố và một `<article>` ở danh sách.
Nút tải Nhẹ Tênh tự lấy bản mới từ `version.json` của kho nhe-tenh. Ghi Dấu và Cú Học Giỏi trỏ tới trang phát hành mới nhất.
