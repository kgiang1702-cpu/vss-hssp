# HSSP VSS 2.1

## Kiểm nguồn trước khi dựng

Mỗi lần nhận SKU, lập phiếu theo từng nhóm dưới đây. Ghi nguồn cụ thể (trang, dòng, tên tệp), trạng thái đã xác nhận, thiếu, mâu thuẫn, đề xuất hoặc không áp dụng. Tự tra trước rồi chỉ hỏi gộp các điểm còn thiếu, chỉ rõ ảnh hoặc số cần bổ sung. Dừng phần chưa chắc, tiếp tục phần độc lập. Không dùng dữ liệu mẫu để lấp chỗ trống. Chỉ xuất bản duyệt có đánh dấu nếu còn điểm mở.

- Nhận diện gồm mã, tên, designer, mùa, ngày phát hành, dòng hàng và phiên bản.
- USP gồm form, chi tiết thiết kế, công năng, đối tượng và hoàn cảnh mặc.
- Vải gồm tên, thành phần, định lượng, độ giãn, mã bảng. Kiểm tra phụ liệu, số lượng, màu nút, màu bán, mã màu riêng từng mã và đợt đặt.
- Kỹ thuật gồm dải size, cách đo, ngang ngực, dài áo, ngang eo nếu cần so sánh, dung sai từng vị trí, ngưỡng vòng ngực và eo, lưu ý chọn size.
- Hình ảnh gồm ảnh sản phẩm từng màu, trước/nghiêng/sau, cách mặc, size và số đo mẫu fitting. Bảng hướng dẫn đo riêng cần ảnh phẳng trước/sau đúng SKU, đường đo và chữ A/B khớp bảng.
- Bảo quản, lưu ý nội y và độ ôm phải khớp màu, chất liệu và thiết kế. Không tự áp dụng khuyến nghị tăng size, mức sai lệch 1–2 cm hoặc 5–10% màu từ mẫu khác.
- Duyệt PNG/PDF rồi mới chuyển sang thiết kế Canva đích. Nếu chưa rõ file đích, hỏi. Không ghi vào file thông số. Đặt Size.png thành lớp ảnh riêng khi cần ảnh. Khi cần sửa từng ô, dùng PPTX chứa các ô chữ và đường kẻ tách riêng. Kiểm tra bản nhập, giữ tỷ lệ, tránh chồng cả hai bảng.

## Nguồn số đo

Đọc https://canva.link/l6rsgncfuxmmkuy theo trang, chỉ từ 1 đến 33. Mốc THÔNG SỐ MẪU + CHƯA SX ở trang 33. Nếu mốc xuất hiện sớm hơn, dừng ngay trước mốc. Nếu mốc dịch hoặc mất, xác minh phạm vi trước khi dùng. Không lấy bảng sau mốc. Chỉ nhận trang đúng SKU trong nội dung, đủ toàn bộ size sản xuất và dung sai của các dòng cần dùng. Dung sai có thể đứng trước hoặc sau dãy số. Không cộng dung sai vào số đo. Nếu không có bảng đạt yêu cầu, xin tệp đính kèm hoặc số đo trực tiếp. Nếu đầu vào khác nguồn, nêu cả hai và hỏi phiên bản áp dụng.

Đọc theo tên vị trí, không bê ký tự kỹ thuật sang bảng bán hàng. Dài thân, dài tính cả dây, dài áo ngoài và dài đến chân ngực khác nhau. Ngang lai không phải ngang eo. Nếu có nhiều cách đo và hình chưa rõ, hỏi. Giữ đúng A/B của người dùng hoặc ảnh đã xác minh. Mặc định A ngang ngực, B dài áo cho mẫu thông thường. Với Ember A ngang ngực mặt trước, B dài áo mặt sau, mũi tên vàng. Thêm dòng XS trước S và XL sau L khi có nguồn. Với bốn số thiếu nhãn phải hỏi XS–L hay S–XL. Không nội suy hàng mới.

Chuyển số thành chuỗi measurements theo example.txt, thêm dòng SIZE XS S M L XL theo size thực tế. Ba số không nhãn mặc định S M L khi không có nguồn trái ngược. Có thể thêm NGANG EO để so, không in cột này. Dấu < đầu chuỗi áp dụng cả dòng. Nếu thiếu dấu cho vòng đo, hỏi trước khi thêm. Nếu số giảm, số lượng lệch hay ký hiệu mâu thuẫn, yêu cầu xác minh. Dài bằng nhau có thể hợp lệ. Kiểm tra hình sau khi xuất.

Chạy python scripts/size.py references/example.txt để xuất Size.png, Size.pdf và Size.pptx. Chạy python scripts/test_size.py để kiểm tra. Chạy build.py như SKILL.md để chèn bảng vào HSSP. Trường verified_fabric là khóa vải đã đối chiếu. Đọc SKU-review.json với từng dòng [size, bust hoặc belt, ngưỡng đề xuất, SKU nguồn, trang Canva, chênh lệch ngang mới trừ cũ tính bằng cm]. Ngưỡng vòng lấy từ ảnh bảng khách hàng cùng tên, trang Canva là nguồn ngang và dài. Giữ báo cáo nội bộ ngoài ảnh khách hàng.

## So sánh và duyệt

Chỉ đối chiếu cùng vải, độ giãn, form và cách đo tương thích. Kiểm tra lại các ứng viên bằng ảnh và Sheets. history.json là dữ liệu đối chiếu ban đầu từ ảnh người dùng và Canva. So ngang ngực cho vòng ngực và ngang eo cho vòng eo theo đúng nhãn size. Không suy vòng eo từ ngang ngực. Ưu tiên trùng khớp, rồi liệt kê mẫu gần nhất kèm độ lệch. max_delta mặc định 0, khi chưa thống nhất mức chênh nhỏ hãy thử mức lệch gần nhất để trình riêng và hỏi trước khi áp dụng. Không dùng dung sai sản xuất làm ngưỡng so sánh. Không nhân đôi ngang áo. Không ghi đè số người dùng. Không gộp trung bình. Nếu mẫu khác nhau, nêu từng phương án và lý do, chờ duyệt trước khi điền. Khi duyệt, bổ sung vào measurements và lưu nguồn quyết định.

Các điểm kiểm tra ban đầu
- AHD02 Coco trang 14 có dài cả dây 46/48/50/52 và dài thân 35/37/39/41. AY02 Sera trang 21 là nylon, không ghép với Rib cotton.
- ATD03 Ember dùng ATD03.txt theo ảnh áo đen mới được duyệt. Ưu tiên bảng này cho khách hàng, kể cả khi dài áo khác trang kỹ thuật 29. Không dùng bảng áo đỏ cũ. Form ôm sát nhưng vẫn thoải mái, khách không quen mặc ôm có thể tăng 1 size. Chưa có ngang eo để so với SKU khác.
- ATL01 trang 9, ATN01 trang 10 và ATL02 trang 11 có khác biệt với ảnh về ngang ngực hoặc dải size. ATL05/06 trang 30/31 dài 48/50/52 khác bảng HSSP cũ 51/52/53. Trang 13 có cả ATL02 và ATN02. Không dùng các bản xung đột làm chuẩn khi chưa rõ phiên bản. Không suy SKU Solf chỉ từ dãy số.

## /learn

Mỗi khi nhận prompt hoặc phản hồi trong ngữ cảnh truy cập được, kể cả khi không gõ /learn, phân loại quy tắc chung, ngoại lệ theo SKU và ví dụ. Ghi thay đổi có ý nghĩa vào references/learn.md kèm nguồn, phạm vi, giá trị trước/sau và trạng thái. Gộp quy tắc chung rõ ràng vào quy trình, số riêng theo SKU chỉ cập nhật lịch sử khi được duyệt. Bỏ trùng, hỏi khi mâu thuẫn, không lưu thông tin cá nhân không cần thiết. Kiểm thử lại và đóng gói phiên bản mới nếu thay đổi. Khi không có quyền ghi bản chính, trả bản cập nhật để dùng tiếp. Không tuyên bố đồng bộ các cuộc trò chuyện ngoài phạm vi truy cập.

## Rà soát HSSP cùng chất liệu và màu

1. Đọc đủ các dòng có dữ liệu trên TỔNG QUAN MẪU, kiểm tra lại tiêu đề E–M. Dò cột K theo tên vải, mã bảng và định lượng. Chuẩn hóa chữ hoa, khoảng trắng và dấu để tìm ứng viên (Umi, Umì), kiểm tra đúng cột để loại tên sản phẩm chứa chuỗi tương tự. Đối chiếu với Thư viện vải. Với nhiều loại vải, xử lý từng loại riêng.
2. So cột M theo tên và mã màu, giữ số 0 đầu mã. Mở các HSSP từ liên kết ở cột I. Nếu chỉ có tên, tìm trên Canva theo SKU, kiểm tra mã ở đầu từng trang, cả file ghép. Ưu tiên cùng mã vải, định lượng và mã màu. Khi chỉ khớp tên vải hoặc khác định lượng, chỉ kế thừa phần có bằng chứng áp dụng chung hoặc được người dùng chỉ định.
3. Đọc phần chất liệu, giặt và bảo quản của từng mã. Tái sử dụng nội dung đã duyệt khi tương thích. Giữ đúng thời gian ngâm, số lần giặt riêng và phạm vi màu. Loại hướng dẫn cho phụ liệu hoặc màu không có ở mẫu mới. Không tự suy màu cần ngâm theo cảm nhận. Không chuyển thông số mẫu mặc, công năng, phụ liệu hay số đo giữa SKU.
4. Trong báo cáo nội bộ ghi tab, hàng, SKU, URL, trang, biến thể vải, màu và nội dung dùng chung. Khi nguồn đồng nhất, tự áp dụng. Chỉ hỏi phần còn thiếu, không truy cập được hoặc mâu thuẫn sau đối chiếu. Nếu chưa có ánh xạ màu với định lượng, liệt kê các loại đã xác nhận, không tự gán từng màu.
5. Kiểm thử ACL02 trên dữ liệu lần 1. Dò được ATD10, ATD02, ATD04 với AT17375 và nhận ra tím lilac #81 ở ATD10. Người dùng xác nhận áp dụng chung cho cả hai loại Umi của ACL02. Ngâm riêng đen và tím trong nước mát 30 phút, giặt riêng 1–2 lần đầu, những lần giặt máy sau tách sáng và tối. Không áp quy tắc này mặc định cho mọi áo tím.
