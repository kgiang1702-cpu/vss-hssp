# vss-hssp
VSS LABEL - Skill HSSP &amp; Fitting

[Đọc sổ tay team](hssp-vss/README.md) · [Mẫu viết skill mới](hssp-vss/MAU-SKILL.md) · [Tải phiên bản mới nhất](https://github.com/kgiang1702-cpu/vss-hssp/releases/latest)


Nội bộ R&D. Gói có ảnh fitting và thông tin sản phẩm. Chỉ cấp quyền cho tài khoản được phép. Không đưa thư mục cài vào dự án công khai.

## Cài cho team

Tải hssp-vss-vX.Y.zip từ Releases của kho private và giải nén. Mở terminal ở thư mục vừa giải nén. Cài Python 3.10+, LibreOffice (soffice trong PATH), font Muli và chạy:

    python -m pip install -r requirements.txt
    python install.py "D:\VSS" codex claude gemini antigravity

Thay D:\VSS bằng thư mục dự án có sẵn. Có thể chỉ ghi một tên công cụ. Mở lại dự án, yêu cầu “Dùng hssp-vss làm HSSP cho SKU …, gửi brief chữ trước”. Codex dùng .agents/skills, Claude Code dùng .claude/skills, Gemini CLI dùng .gemini/skills, Antigravity dùng .agent/skills. Nếu bản Antigravity dùng .agents/skills thì chọn codex. Với Gemini web, cần Gemini CLI hoặc đọc SKILL.md và cung cấp tài liệu tham chiếu thủ công. Nếu ứng dụng không nhận skill, yêu cầu đọc trực tiếp hssp-vss/SKILL.md. Quyền đọc Sheets, Canva và công cụ chỉnh ảnh phải có riêng. Không gán dữ liệu mẫu cho SKU mới.

## Phiên bản

Mỗi lần đẩy thay đổi skill lên main, GitHub Actions chạy kiểm thử và tạo Release riêng tư. Lần đầu v2.7, sau đó v2.8, v2.9, v3.0. Phiên bản phát hành nằm ở tag và VERSION trong ZIP. Đợi lần phát hành xong trước khi đẩy tiếp. Không sửa tag đã phát hành. Chỉnh trong chat chưa đẩy lên main sẽ không tạo release. Máy thành viên tải bản mới và chạy lại install.py. Bản đã cài được chuyển thành bản sao dự phòng trong dự án.

