# BỆNH VIỆN HÒA BÌNH
# BIÊN BẢN HẬU KIỂM TRUY CẬP KHẨN CẤP BREAK GLASS

## PHẦN A – BIỂU MẪU HẬU KIỂM

### 1. Thông tin yêu cầu

| Nội dung | Thông tin |
|---|---|
| Mã yêu cầu | |
| Mã nhân viên yêu cầu | |
| Vai trò | |
| Khoa công tác | |
| Mã bệnh nhân | |
| Lý do truy cập | |
| Ghi chú bổ sung | |
| Thời điểm yêu cầu | |
| Thời điểm cấp quyền | |
| Phạm vi được cấp quyền | |
| Thời điểm hết hạn | |
| Phương thức xác thực | |
| Hình thức phê duyệt | |
| Người phê duyệt (nếu có) | |

### 2. Nội dung rà soát

| STT | Tiêu chí | Đạt/Không đạt/Chưa xác minh | Minh chứng |
|---|---|---|---|
| 1 | Người yêu cầu có đủ thẩm quyền | | |
| 2 | Lý do cấp cứu chính đáng | | |
| 3 | Xác thực MFA thành công | | |
| 4 | Quy trình phê duyệt phù hợp | | |
| 5 | Truy cập đúng bệnh nhân | | |
| 6 | Truy cập đúng phạm vi cho phép | | |
| 7 | Truy cập trong thời hạn cấp quyền | | |
| 8 | Nhật ký được ghi nhận đầy đủ | | |
| 9 | Cảnh báo ATTT đúng thời hạn | | |
| 10 | Quyền truy cập được vô hiệu hóa khi hết hạn | | |
| 11 | Không có dấu hiệu lạm dụng hoặc sao chép trái phép | | |
| 12 | Hậu kiểm hoàn thành trong 24 giờ | | |

### 3. Kết luận hậu kiểm

- [ ] Truy cập hợp lệ.
- [ ] Truy cập không hợp lệ.
- [ ] Chưa đủ minh chứng để kết luận.
- [ ] Hậu kiểm quá hạn.
- [ ] Cần điều tra bổ sung.

Nhận xét:

....................................................................

Biện pháp xử lý:

....................................................................

### 4. Xác nhận

- Mã người hậu kiểm:
- Vai trò người hậu kiểm:
- Thời điểm hậu kiểm:
- Chữ ký người hậu kiểm:

---

## PHẦN B – VÍ DỤ HẬU KIỂM GIẢ LẬP

### 1. Thông tin yêu cầu

| Nội dung | Thông tin |
|---|---|
| Mã yêu cầu | BG-DEMO-001 |
| Mã nhân viên | BS03 |
| Vai trò | Bác sĩ trực cấp cứu |
| Khoa công tác | Emergency |
| Mã bệnh nhân | BN08 |
| Lý do truy cập | LR-1 – Nhu cầu cấp cứu |
| Tình huống giả lập | Cần xem thông tin dị ứng thuốc để hỗ trợ điều trị |
| Thời điểm yêu cầu | 18/12/2026 – 09:58 |
| Thời điểm cấp quyền | 18/12/2026 – 10:00 |
| Phạm vi | Hồ sơ bệnh nhân BN08 |
| Thời điểm hết hạn | 18/12/2026 – 10:30 |
| Phương thức xác thực | MFA qua IdP dự phòng |
| Hình thức phê duyệt | Cấp quyền kèm yêu cầu hậu kiểm |
| Người phê duyệt trước | Không có phản hồi trong thời gian chờ giả lập |
| Người hậu kiểm | QL01 |
| Thời điểm hậu kiểm | 18/12/2026 – 22:00 |

### 2. Kết quả rà soát

| STT | Tiêu chí | Kết quả | Minh chứng |
|---|---|---|---|
| 1 | Thẩm quyền người yêu cầu | Chưa xác minh | Chưa kiểm tra RBAC thực tế |
| 2 | Lý do cấp cứu | Đạt trong mô phỏng | LR-1 và tình huống giả lập |
| 3 | Xác thực MFA | Đạt trong mô phỏng | TC07, TC42 |
| 4 | Quy trình phê duyệt | Đạt trong mô phỏng | TC16, TC42 |
| 5 | Giới hạn bệnh nhân | Đạt trong mô phỏng | TC44, TC45 |
| 6 | Giới hạn thao tác trên hồ sơ | Chưa xác minh | Chưa kiểm soát quyền đọc/ghi thực tế |
| 7 | Giới hạn thời gian | Đạt trong mô phỏng | TC24, TC25 |
| 8 | Ghi nhận nhật ký yêu cầu | Đạt trong mô phỏng | TC27–TC29 |
| 9 | Thời hạn cảnh báo | Đạt trong mô phỏng | TC47 |
| 10 | Vô hiệu hóa quyền khi hết hạn | Đạt trong mô phỏng | TC25, TC46 |
| 11 | Không sao chép dữ liệu trái phép | Chưa xác minh | Chưa giám sát hành vi sao chép |
| 12 | Hậu kiểm trong 24 giờ | Đạt trong mô phỏng | TC48 |

### 3. Kết luận hậu kiểm

- Trạng thái chương trình mô phỏng: CLOSED.
- Thời gian hậu kiểm: 12 giờ kể từ thời điểm cấp quyền.
- Kết quả kiểm tra thời hạn: Đạt.
- Đánh giá tổng thể: Logic cấp quyền và hậu kiểm đáp ứng các điều kiện đã kiểm thử. Chưa đủ minh chứng để khẳng định việc truy cập hoàn toàn hợp lệ trong môi trường thực tế.

### 4. Kiến nghị

- Triển khai xác thực MFA và IdP dự phòng thực tế.
- Kiểm tra vai trò và thẩm quyền của người yêu cầu, người phê duyệt và người hậu kiểm.
- Ghi nhật ký từng thao tác trên hồ sơ bệnh án.
- Kiểm soát hành vi sao chép và xuất dữ liệu.
- Lưu trữ nhật ký tập trung và chống sửa đổi.

### 5. Xác nhận giả lập

- Người hậu kiểm: QL01.
- Thời điểm: 18/12/2026 – 22:00.
- Minh chứng liên quan: TC42, TC44–TC48.
- Toàn bộ thông tin trong biên bản là dữ liệu giả lập phục vụ học tập.