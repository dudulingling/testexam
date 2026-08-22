# Ứng Dụng Ôn Thi Trắc Nghiệm Tin Học ĐHKS 🎓

Trang web thi trắc nghiệm trực tuyến chuẩn 6 Module Tin học cơ bản ĐHKS với 79 câu hỏi có đáp án chính xác, giao diện hiện đại (Glassmorphism Dark/Light theme), đầy đủ hiệu ứng âm thanh và hình ảnh phản hồi Đúng / Sai.

🌐 **Trang web trực tuyến (GitHub Pages)**: [https://dudulingling.github.io/testexam/](https://dudulingling.github.io/testexam/)

---

## ✨ Tính Năng Nổi Bật

- **🎯 79 Câu hỏi trích xuất chuẩn 100% từ tài liệu gốc**:
  - **Module 01**: Hiểu biết về CNTT cơ bản (20 câu)
  - **Module 02**: Sử dụng máy tính cơ bản (10 câu)
  - **Module 03**: Xử lý văn bản cơ bản - Word (14 câu)
  - **Module 04**: Sử dụng bảng tính cơ bản - Excel (12 câu)
  - **Module 05**: Sử dụng trình chiếu cơ bản - PowerPoint (13 câu)
  - **Module 06**: Sử dụng Internet cơ bản (10 câu)
- **⚡ 2 Chế độ linh hoạt**:
  - **Luyện tập (Tức thì)**: Hiển thị ngay hiệu ứng đúng/sai, rung lắc (shake), ánh sáng xanh/đỏ (glow), chuỗi streak 🔥 và đáp án chuẩn.
  - **Thi thử (Bấm giờ)**: Đếm ngược 45 phút, chọn đáp án không lộ kết quả, nộp bài tính điểm & xếp loại.
- **🔊 Hệ thống âm thanh Web Audio API**: Tích hợp sẵn bộ tổng hợp âm thanh (tiếng chuông khi đúng, tiếng buzz khi sai, pháo hoa ăn mừng khi đạt điểm cao), hoạt động 100% offline.
- **🗺️ Bản đồ câu hỏi (Question Matrix Grid)**: Lưới 79 câu thể hiện trạng thái màu sắc (Đúng, Sai, Đã làm, Đã đánh dấu, Đang xem).
- **🔀 Đảo ngẫu nhiên câu hỏi & đáp án**: Giúp chống học vẹt vị trí.
- **🔄 Luyện lại các câu sai**: Tự động gom các câu làm sai để ôn tập lại cấp tốc.
- **⌨️ Hỗ trợ phím tắt toàn diện**:
  - `A`, `B`, `C`, `D` hoặc `1`, `2`, `3`, `4`: Chọn đáp án
  - `←` / `→` (hoặc `J` / `K`): Chuyển câu hỏi
  - `F`: Đánh dấu (Bookmark)
  - `M`: Bật/Tắt âm thanh
  - `?`: Mở bảng trợ giúp phím tắt
- **🌓 Giao diện Dark / Light Mode**: Thiết kế Glassmorphism hiện đại, siêu nhẹ, chỉ duy nhất 1 file `index.html`.

---

## 🚀 Hướng Dẫn Sử Dụng Trực Tiếp

1. Truy cập trực tiếp qua đường dẫn: **[https://dudulingling.github.io/testexam/](https://dudulingling.github.io/testexam/)**
2. Hoặc tải file `index.html` về máy và mở bằng bất kỳ trình duyệt nào (Chrome, Edge, Firefox, Safari) mà không cần cài đặt thêm phần mềm nào.

---

## 🛠️ Cấu Trúc Mã Nguồn

- `index.html`: File ứng dụng web hoàn chỉnh duy nhất (chứa toàn bộ giao diện HTML, CSS, JavaScript, bộ dữ liệu câu hỏi và hiệu ứng âm thanh).
- `Tai_lieu_on_tap_DHKS.docx`: Tài liệu đề ôn tập gốc.
- `parse_questions.py`: Script Python trích xuất 79 câu hỏi từ docx sang `questions.json`.
- `build_html.py`: Script Python đóng gói dữ liệu và tạo file `index.html`.
- `questions.json`: Dữ liệu 79 câu hỏi dạng JSON.
