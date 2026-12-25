# dangngocson.com

Trang tĩnh trên GitHub Pages. Trang ứng dụng: https://dangngocson.com/ung-dung/

**Không sửa tay** `ung-dung/index.html` và `ung-dung/<ứng dụng>/index.html`: hai loại tệp này do `nguon/tao-trang.py` dựng ra.

## Trang tự cập nhật thế nào
Workflow **Đồng bộ ứng dụng** chạy mỗi giờ, hoặc bấm Actions > Đồng bộ ứng dụng > Run workflow để chạy ngay.

| Khi | Trang tự đổi |
|---|---|
| Ứng dụng có bản phát hành mới (Releases) | Nút tải, số phiên bản, ngày, dung lượng, "Có gì mới" |
| Ứng dụng thử nghiệm ra bản phát hành đầu tiên | "Đang thử nghiệm" thành nút tải |
| Sửa `gioi-thieu.json` trong kho ứng dụng | Mô tả, chức năng, hướng dẫn, ảnh |
| Kho công khai mới của `future-edu-vn` có `gioi-thieu.json` | Thêm một nhà trên phố, một thẻ và một trang chi tiết |

Bản đánh dấu Pre-release hoặc Draft không được đưa lên trang. Kho riêng tư không đọc được.
"Có gì mới" lấy các dòng gạch đầu dòng ở đầu phần mô tả của bản phát hành.

## Tệp `gioi-thieu.json`
Đặt ở thư mục gốc của kho ứng dụng, nhánh mặc định. Chưa có thì trang dùng tệp cùng tên trong `nguon/ung-dung/`. Mẫu đầy đủ: `nguon/ung-dung/ghi-dau.json`.

| Mục | Ý nghĩa |
|---|---|
| `id`, `ten`, `viec`, `mo_ta`, `may` | Bắt buộc. `id` là đường dẫn, ví dụ `ghi-dau` |
| `thu_tu` | Vị trí trên phố, số nhỏ đứng trước |
| `mien_phi` | `true` thì có tên trong dòng "Không thu tiền" |
| `gioi_thieu`, `hop_voi`, `chuc_nang`, `huong_dan`, `luu_y` | Nội dung trang chi tiết |
| `tai` | Danh sách `{"may":"Android","the":"^v","tep":"\\.apk$"}`: tên máy, mẫu tên thẻ, mẫu tên tệp. Bỏ trống thì tự nhận `.apk`, `.exe`, `.msi` |
| `mo_web` | `{"nhan":"Học trên web","link":"https://..."}` |
| `logo`, `anh` | Đường dẫn ảnh trong kho ứng dụng (png, jpg, webp). `anh` là danh sách `{"tep":"...","ta":"..."}` |

## Dựng thử trên máy
`pip install segno==1.6.6`, rồi `python3 nguon/tao-trang.py --tai-cho`. Giao diện ở `ung-dung/trang.css`, `ung-dung/trang.js`. Thêm `?tv` vào địa chỉ để xem kiểu tivi.

## Tên miền
DNS ở zonedns.vn: 4 bản ghi A của `@` về 185.199.108–111.153, CNAME `www` về dangngocson31.github.io, TXT `_github-pages-challenge-dangngocson31` (giữ lại). Không xóa tệp `CNAME`.
