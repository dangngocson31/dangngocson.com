# dangngocson.com

Trang cá nhân, tĩnh, trên GitHub Pages.

## Trang chủ
"Công cụ theo việc cần làm". Danh sách ở `nguon/trang-chu/cong-cu.json`, dựng bằng `python3 nguon/trang-chu/dung.py` (không sửa tay `index.html`). Giao diện ở `trang-chu/`. `da_thu` chỉ đổi thành `true` khi đã chạy thật.

## Trang Tủ sách (`/tu-sach/`, không liên kết từ trang chủ)
Sách nằm trong `nguon/tu-sach/sach.json`. Chỉ đưa vào sách **đã hết bản quyền** (tác giả và người dịch mất đủ 50 năm) hoặc có giấy phép cho đăng lại.

- Toàn văn: `tu-sach/sach/<id>/<số>.html`, sinh bằng `python3 -I nguon/tu-sach/nhap-sach.py <thư mục chứa các kho nguồn đã clone>` (xem đầu tệp).
- Bản dịch tiếng Việt: `tu-sach/sach/<id>/vi-<số>.html`, viết tay, ghi trên trang là bản dịch máy.
- Sửa xong chạy `python3 nguon/tu-sach/dung.py` để dựng lại `tu-sach/index.html` và `tu-sach/sach/danh-muc.json` (không sửa tay hai tệp này).
- Trang đọc: `tu-sach/doc/`. Sách nói phát bằng trình phát của archive.org, chỉ tải khi người đọc bấm. Giao diện trang chủ ở `tu-sach/`.

`/ung-dung/` chỉ chuyển về trang chủ, giữ địa chỉ vì nút trong ứng dụng Cú Học Giỏi còn trỏ tới.

**Không sửa tay** `ung-dung/index.html` và `ung-dung/<ứng dụng>/index.html`: hai loại tệp này do `nguon/tao-trang.py` dựng ra.

## Trang tự cập nhật thế nào
Workflow **Đồng bộ ứng dụng** được hẹn 15 phút một lần (GitHub có thể chạy trễ), hoặc bấm Actions > Đồng bộ ứng dụng > Run workflow để chạy ngay.

Ngoài ra `trang.js` hỏi thẳng GitHub mỗi khi có người mở trang, nên nút tải, số phiên bản và "Có gì mới" đúng ngay cả khi lịch chưa chạy.

| Khi | Trang tự đổi |
|---|---|
| Ứng dụng có bản phát hành mới (Releases) | Nút tải, số phiên bản, ngày, dung lượng, "Có gì mới" |
| Ứng dụng thử nghiệm ra bản phát hành đầu tiên | "Đang thử nghiệm" thành nút tải |
| Sửa `gioi-thieu.json` trong kho ứng dụng | Mô tả, chức năng, hướng dẫn, ảnh |
| Kho công khai mới của `future-edu-vn` có `gioi-thieu.json` | Thêm một nhà trên phố, một thẻ và một trang chi tiết |

Bản đánh dấu Pre-release hoặc Draft không được đưa lên trang. Kho riêng tư không đọc được.
"Có gì mới" lấy các dòng gạch đầu dòng ở đầu phần mô tả của bản phát hành.

## Thư mục `bevuihoc/`
Bản web Cú Học Giỏi, do `core/build.py` của ứng dụng chép sang. Không sửa tay ở đây.

## Tệp `gioi-thieu.json`
Đặt ở thư mục gốc của kho ứng dụng, nhánh mặc định. Chưa có thì trang dùng tệp cùng tên trong `nguon/ung-dung/`. Mẫu đầy đủ: `nguon/ung-dung/cu-hoc-gioi.json`.

| Mục | Ý nghĩa |
|---|---|
| `id`, `ten`, `viec`, `mo_ta`, `may` | Bắt buộc. `id` là đường dẫn, ví dụ `cu-hoc-gioi` |
| `thu_tu` | Vị trí trên phố, số nhỏ đứng trước |
| `gioi_thieu`, `hop_voi`, `chuc_nang`, `huong_dan`, `luu_y` | Nội dung trang chi tiết |
| `tai` | Danh sách `{"may":"Android","the":"^v","tep":"\\.apk$"}`: tên máy, mẫu tên thẻ, mẫu tên tệp. Bỏ trống thì tự nhận `.apk`, `.exe`, `.msi` |
| `may_them` | `{"iPhone":"..."}`: câu thêm vào dòng thiết bị, chỉ hiện khi bản phát hành có tệp cho máy đó |
| `cai_dat` | Hướng dẫn cài từng bước có hình cho một máy. Cả mục ẩn cho tới khi có tệp cho máy đó. |
| `dang_lam` | `{"iPhone":"..."}`: máy đang phát triển. Trang ghi "đang phát triển" kèm câu này, đồng thời ẩn nút tải, `may_them`, `cai_dat` của máy đó dù bản phát hành có tệp. Mở lại thì xóa mục này |
| `mo_web` | `{"nhan":"Học trên web","link":"https://..."}` |
| `logo`, `anh` | Đường dẫn ảnh trong kho ứng dụng (png, jpg, webp). `anh` là danh sách `{"tep":"...","ta":"..."}` |

## Dựng thử trên máy
`pip install segno==1.6.6`, rồi `python3 nguon/tao-trang.py --tai-cho`. Giao diện ở `ung-dung/trang.css`, `ung-dung/trang.js`. Thêm `?tv` vào địa chỉ để xem kiểu tivi.

## Tên miền
DNS ở zonedns.vn: 4 bản ghi A của `@` về 185.199.108–111.153, CNAME `www` về dangngocson31.github.io, TXT `_github-pages-challenge-dangngocson31` (giữ lại). Không xóa tệp `CNAME`.

## Trang Tổng hợp vibe code
https://dangngocson.com/vibe-code/ — tổng hợp, chấm điểm ứng dụng làm bằng AI trên GitHub, có mục tác giả Việt Nam.

| Tệp | Vai trò |
|---|---|
| `nguon/vibe-code/quet.py` | Quét GitHub, ghi `vibe-code/du-lieu.json`. Workflow **Quét vibe code** chạy 02:41 hằng ngày (Actions > Quét vibe code > Run workflow để chạy ngay). Quét được quá ít dự án thì giữ dữ liệu cũ |
| `nguon/vibe-code/khung.html` | Giao diện. **Không sửa tay** `vibe-code/index.html`: chạy `python3 nguon/vibe-code/dung-trang.py` để dựng lại |
| `nguon/vibe-code/dich.json` | Bản dịch tiếng Việt của mô tả, theo `chủ/kho`. Mô tả chưa có bản dịch hiện nguyên bản |
| `nguon/vibe-code/loai-tru.json` | Các kho không đưa lên trang. Ngoài ra `quet.py` tự loại kho có từ khóa nội dung người lớn, khai thác lỗ hổng, vượt kiểm duyệt, bẻ khóa |

Trang không nêu tên kho để lộ tệp `.env`, chỉ đếm chung.
