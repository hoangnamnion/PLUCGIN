# Mẫu plugin LU NAMNION

Bộ khung để tạo plugin SketchUp mới trong bộ **LU NAMNION**, luôn đúng quy định chung.

## Quy định chung (mọi plugin đều phải theo)

| Mục | Quy định |
|---|---|
| Menu | `Extensions > LU NAMNION > <Tên plugin> > <lệnh>` (chung một menu LU NAMNION) |
| Tên extension | `LU NAMNION - <Tên plugin>` |
| Tác giả | `NẠP CAD 20K` |
| Thanh công cụ | Chung 1 thanh tên `LU NAMNION`, mỗi plugin 1 nút |
| Màu chủ đạo | Hồng. Hồng chính `#E91E8C`, hồng viền đậm `#960A55`, chữ/hình trắng |
| Icon | 2 file PNG: `icon_16.png` (16x16) và `icon_24.png` (24x24), nền trong suốt |
| Đơn vị nhập | mm. Số âm = ngược chiều (không dùng ô chọn +X/-X) |
| Hộp thoại | Chỉ hỏi thông số thật sự cần; cái nào lấy được từ vật đang chọn thì tự lấy |
| Hoàn tác | Mọi thao tác bọc trong `start_operation` / `commit_operation` để Ctrl+Z 1 lần |
| Cài đặt | File `.rbz` qua Window > Extension Manager > Install Extension |

## Tạo plugin mới (cách nhanh)

Cần cài Python 3 (và `pip install pillow` nếu muốn dùng lại icon).

```
python3 new_plugin.py ke_nan_cheo "Kệ nan chéo" "Tạo kệ nan chéo 45 độ"
```

- Tham số 1: tên file, **không dấu, không khoảng trắng** (a-z, 0-9, `_`)
- Tham số 2: tên hiển thị trên menu và thanh công cụ
- Tham số 3: mô tả ngắn (không bắt buộc)

Kết quả nằm trong thư mục `dist/`:
- `ke_nan_cheo.rbz`: file cài vào SketchUp
- `ke_nan_cheo_src/`: mã nguồn để chỉnh sửa tiếp

Sau đó mở `dist/<tên>_src/<tên>/main.rb`, viết chức năng vào đoạn
`VIẾT CHỨC NĂNG CỦA PLUGIN Ở ĐÂY`, rồi nén lại thành `.rbz`
(nén 2 thứ: file `<tên>.rb` và thư mục `<tên>/`, đổi đuôi `.zip` thành `.rbz`).
**Không sửa** phần "MENU + THANH CÔNG CỤ".

## Tạo plugin mới (cách thủ công, không cần Python)

1. Sao chép `mau_plugin.rb` và thư mục `mau_plugin/`.
2. Đổi tên thành `<tên_của_bạn>.rb` và `<tên_của_bạn>/`.
3. Trong cả 2 file `.rb`, thay các chỗ trống:
   - `{{SLUG}}` = tên file không dấu
   - `{{MODULE}}` = tên module viết hoa chữ đầu (ví dụ `KeNanCheo`)
   - `{{TEN}}` = tên hiển thị
   - `{{MO_TA}}` = mô tả ngắn
4. Nén `<tên>.rb` + thư mục `<tên>/` thành `.zip`, đổi đuôi thành `.rbz`.

## Lời nhắn mẫu để giao cho người khác / AI viết plugin

> Viết plugin SketchUp (Ruby, đóng gói .rbz) cho chức năng: <MÔ TẢ>.
> Theo đúng mẫu LU NAMNION đính kèm: menu `Extensions > LU NAMNION > <Tên> > ...`,
> tên extension `LU NAMNION - <Tên>`, tác giả `NẠP CAD 20K`, nút trên thanh công cụ
> `LU NAMNION` với icon nền hồng (#E91E8C). Hộp thoại chỉ hỏi thông số cần thiết,
> đơn vị mm, số âm là ngược chiều. Tự lấy kích thước từ vật đang chọn nếu có thể.
> Mọi thao tác phải hoàn tác được bằng 1 lần Ctrl+Z.

## Lưu ý khi cài

- Gỡ bản cũ (Uninstall) và tắt hẳn SketchUp trước khi cài bản mới, nếu không có thể vẫn chạy bản cũ.
- Dòng "Unsigned" trong Extension Manager là bình thường với plugin tự viết.
- Mỗi lần cập nhật nhớ tăng `ex.version` trong file loader.
