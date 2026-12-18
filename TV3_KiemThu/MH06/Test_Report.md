# MH-06 – BÁO CÁO KIỂM THỬ BREAK GLASS

## 1. Thông tin chung

- Dự án: Case Study 1.1A – Bệnh viện Hòa Bình.
- Người thực hiện: Thành viên 3.
- Đối tượng kiểm thử: Cơ chế truy cập khẩn cấp Break Glass.
- Môi trường: Windows 11, Python 3.13.3, Visual Studio Code.
- Phương pháp: Kiểm thử thủ công, kiểm thử đơn vị và kiểm thử tích hợp.
- Công cụ: Python unittest.
- Dữ liệu: Dữ liệu giả lập.

## 2. Mục tiêu kiểm thử

Kiểm chứng logic của cơ chế Break Glass, bảo đảm khả năng truy cập hồ sơ bệnh án trong tình huống cấp cứu, đồng thời kiểm soát quyền truy cập, xác thực, phê duyệt, ghi nhật ký, cảnh báo và hậu kiểm.

## 3. Kết quả tổng hợp

| Nhóm kiểm thử | Mã kiểm thử | Tổng số | PASS | FAIL |
|---|---|---:|---:|---:|
| Kiểm tra đầu vào | TC01–TC05 | 5 | 5 | 0 |
| Xác thực MFA và IdP | TC06–TC11 | 6 | 6 | 0 |
| Phê duyệt | TC12–TC17 | 6 | 6 | 0 |
| Quyền truy cập tạm thời | TC18–TC26 | 9 | 9 | 0 |
| Nhật ký và cảnh báo | TC27–TC32 | 6 | 6 | 0 |
| Hậu kiểm | TC33–TC38 | 6 | 6 | 0 |
| Kiểm thử tích hợp | TC39–TC48 | 10 | 10 | 0 |
| Tổng cộng | | 48 | 48 | 0 |

Tỷ lệ thành công: 100%.

## 4. Kết quả kiểm thử chi tiết

### 4.1. Kiểm tra dữ liệu đầu vào

| Mã | Đầu vào | Mong đợi | Thực tế | Đánh giá |
|---|---|---|---|---|
| TC01 | BN08, LR-1 | Chấp nhận | True | PASS |
| TC02 | Thiếu mã bệnh nhân | Từ chối | False | PASS |
| TC03 | Thiếu lý do | Từ chối | False | PASS |
| TC04 | LR-5, không có ghi chú | Từ chối | False | PASS |
| TC05 | LR-5, có ghi chú | Chấp nhận | True | PASS |

### 4.2. Kiểm thử xác thực MFA và IdP

| Mã | Đầu vào | Kết quả mong đợi | Kết quả thực tế | Đánh giá |
|---|---|---|---|---|
| TC06 | IdP chính hoạt động, MFA đúng | Xác thực thành công qua IdP chính | True – Primary IdP | PASS |
| TC07 | IdP chính ngừng hoạt động, IdP dự phòng hoạt động | Xác thực qua IdP dự phòng | True – Backup IdP | PASS |
| TC08 | Cả hai IdP ngừng hoạt động | Từ chối xác thực | False | PASS |
| TC09 | Thời gian xác thực 61 giây | Từ chối do quá thời gian | False | PASS |
| TC10 | MFA không chính xác | Từ chối xác thực | False | PASS |
| TC11 | MFA sai lần thứ ba | Hủy yêu cầu, thông báo khóa 15 phút | Request cancelled - Locked for 15 minutes | PASS |

### 4.3. Kiểm thử phê duyệt

| Mã | Đầu vào | Kết quả mong đợi | Kết quả thực tế | Đánh giá |
|---|---|---|---|---|
| TC12 | BS03, QL01, khác khoa, đồng ý | Phê duyệt thành công | True | PASS |
| TC13 | Người yêu cầu tự phê duyệt | Từ chối | False | PASS |
| TC14 | Người phê duyệt cùng khoa | Từ chối | False | PASS |
| TC15 | Chờ phê duyệt 119 giây | Tiếp tục chờ | Waiting for approval | PASS |
| TC16 | Chờ phê duyệt 120 giây | Cho phép theo cơ chế hậu kiểm | Post-review required within 24 hours | PASS |
| TC17 | Người phê duyệt từ chối | Không cấp quyền | False | PASS |

### 4.4. Kiểm thử quyền truy cập tạm thời

| Mã | Đầu vào | Kết quả mong đợi | Kết quả thực tế | Đánh giá |
|---|---|---|---|---|
| TC18 | BS03, BN08, đã phê duyệt | Cấp quyền trong 30 phút | Quyền được tạo, thời hạn đúng | PASS |
| TC19 | Chưa được phê duyệt | Không cấp quyền | None | PASS |
| TC20 | Thời hạn 61 phút | Không cấp quyền | None | PASS |
| TC21 | BS03 truy cập BN08 sau 10 phút | Cho phép | True | PASS |
| TC22 | BS03 truy cập BN01 | Từ chối ngoài phạm vi | False | PASS |
| TC23 | DD01 sử dụng quyền của BS03 | Từ chối sai người dùng | False | PASS |
| TC24 | Truy cập tại phút thứ 29 | Cho phép | True | PASS |
| TC25 | Truy cập tại phút thứ 30 | Từ chối và vô hiệu hóa quyền | False, active=False | PASS |
| TC26 | Quyền đã bị thu hồi | Từ chối | False | PASS |

### 4.5. Kiểm thử nhật ký và cảnh báo

| Mã | Đầu vào | Kết quả mong đợi | Kết quả thực tế | Đánh giá |
|---|---|---|---|---|
| TC27 | Yêu cầu được cấp quyền, lý do LR-1 | Ghi đúng trạng thái và lý do | GRANTED, LR-1 | PASS |
| TC28 | Yêu cầu bị từ chối | Ghi trạng thái DENIED | DENIED | PASS |
| TC29 | Tạo hai bản ghi nhật ký | Có hai bản ghi | 2 | PASS |
| TC30 | Cảnh báo sau 2 phút | Đúng thời hạn | True | PASS |
| TC31 | Cảnh báo sau 5 phút | Đúng thời hạn | True | PASS |
| TC32 | Cảnh báo sau 6 phút | Quá thời hạn | False | PASS |

### 4.6. Kiểm thử hậu kiểm

| Mã | Đầu vào | Kết quả mong đợi | Kết quả thực tế | Đánh giá |
|---|---|---|---|---|
| TC33 | Hậu kiểm sau 12 giờ, lý do hợp lệ | Hoàn tất đúng hạn | True, CLOSED | PASS |
| TC34 | Hậu kiểm đúng 24 giờ | Đúng thời hạn | True | PASS |
| TC35 | Hậu kiểm sau 25 giờ | Đánh dấu quá hạn | False | PASS |
| TC36 | Truy cập không có lý do chính đáng | Yêu cầu điều tra | INVESTIGATION_REQUIRED | PASS |
| TC37 | Người yêu cầu tự hậu kiểm | Từ chối | None | PASS |
| TC38 | Không có nhận xét hậu kiểm | Từ chối | None | PASS |

### 4.7. Kiểm thử tích hợp

| Mã | Đầu vào | Kết quả mong đợi | Kết quả thực tế | Đánh giá |
|---|---|---|---|---|
| TC39 | Yêu cầu hợp lệ, MFA đúng, được phê duyệt | Cấp quyền Break Glass | Quyền được tạo | PASS |
| TC40 | Thiếu lý do truy cập | Từ chối và ghi nhật ký | None, DENIED | PASS |
| TC41 | MFA thất bại | Từ chối và ghi nhật ký | None, DENIED | PASS |
| TC42 | IdP chính ngừng hoạt động, IdP dự phòng hoạt động, chờ 120 giây | Cấp quyền kèm hậu kiểm | Quyền được tạo, yêu cầu hậu kiểm trong 24 giờ | PASS |
| TC43 | Người phê duyệt từ chối | Không cấp quyền | None | PASS |
| TC44 | Truy cập đúng bệnh nhân trong thời hạn | Cho phép | True | PASS |
| TC45 | Truy cập bệnh nhân ngoài phạm vi | Từ chối | False | PASS |
| TC46 | Quyền truy cập hết hạn | Từ chối | False | PASS |
| TC47 | Yêu cầu khẩn cấp được cấp quyền | Tạo một cảnh báo đúng hạn | True, 1 cảnh báo | PASS |
| TC48 | Hậu kiểm hợp lệ sau 12 giờ | Hoàn tất đúng hạn | CLOSED, True | PASS |

## 5. Minh chứng thực nghiệm

Các minh chứng được lưu trong thư mục evidence:

- 01_validate_request.png
- 02_authenticate_mfa.png
- 03_approval_testing.png
- 04_temporary_access.png
- 05_audit_and_alert.png
- 06_post_review.png
- 07_integration_testing.png
- 08_unittest_results.png
- 08_unittest_results.txt

Kết quả kiểm thử tự động ghi nhận:

Ran 48 tests in 0.003s

OK

## 6. Rủi ro còn lại và giới hạn

| Rủi ro còn lại | Giới hạn của mô hình | Đề xuất khi triển khai thực tế |
|---|---|---|
| Cả hai IdP ngừng hoạt động | Không thể xác thực | Xây dựng phương án duy trì hoạt động cấp cứu |
| Lạm dụng quyền Break Glass | Chưa xác minh tình huống cấp cứu thực tế | Giám sát và hậu kiểm độc lập |
| Nhật ký bị sửa hoặc xóa | Nhật ký lưu trong bộ nhớ Python | Lưu trữ nhật ký tập trung, chống sửa đổi |
| Tài khoản bị chiếm đoạt | MFA chỉ được mô phỏng | Triển khai MFA thực tế |
| Cảnh báo không đến người phụ trách | Chưa gửi thông báo thực tế | Tích hợp hệ thống cảnh báo ATTT |
| Người không đủ thẩm quyền phê duyệt | Chưa kiểm tra vai trò từ cơ sở dữ liệu | Áp dụng RBAC và kiểm tra thẩm quyền |
| Sao chép dữ liệu bệnh nhân | Chưa kiểm soát hành vi sao chép | Giới hạn xuất dữ liệu và giám sát truy cập |

## 7. Kết luận

Toàn bộ 48 trường hợp kiểm thử tự động đều đạt kết quả mong đợi.

Mô hình Break Glass minh họa khả năng cân bằng giữa tính sẵn sàng, tính bí mật và trách nhiệm giải trình trong hệ thống hồ sơ bệnh án điện tử.

Kết quả chỉ xác nhận logic trong phạm vi mô phỏng, không khẳng định hệ thống thực tế đã đáp ứng đầy đủ các yêu cầu an toàn thông tin.


