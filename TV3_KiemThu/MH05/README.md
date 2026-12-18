# MH-05 – Phát hiện truy cập hồ sơ bệnh án ngoài khoa

## 1. Mục tiêu

Mô phỏng tình huống điều dưỡng DD_DEMO_12 truy cập hồ sơ bệnh án ngoài phạm vi khoa phụ trách tại Bệnh viện Hòa Bình. Sử dụng truy vấn SQL để phát hiện các lượt truy cập bất thường phục vụ quá trình điều tra và rà soát an toàn thông tin.

## 2. Môi trường thực nghiệm

- Hệ quản trị cơ sở dữ liệu: MySQL Server.
- Công cụ thực thi truy vấn: MySQL Workbench.
- Công cụ quản lý mã nguồn: Visual Studio Code.
- Cơ sở dữ liệu: hospital_security.

## 3. Dữ liệu giả lập

Cơ sở dữ liệu gồm ba bảng:

- users: 6 nhân viên bệnh viện.
- patients: 8 bệnh nhân giả lập.
- access_logs: 16 lượt truy cập hồ sơ bệnh án.

Trong đó, 12 lượt truy cập thuộc cùng khoa và 4 lượt truy cập ngoài khoa được thiết kế để mô phỏng sự cố.

## 4. Phương pháp phát hiện

Sử dụng JOIN để kết hợp thông tin nhật ký truy cập, nhân viên và bệnh nhân. So sánh khoa của nhân viên với khoa của bệnh nhân để phát hiện các lượt truy cập ngoài phạm vi khoa.

Điều kiện phát hiện:

`WHERE u.department <> p.department`

## 5. Kết quả thực nghiệm

Truy vấn phát hiện được 4 lượt truy cập ngoài khoa của tài khoản DD_DEMO_12, thuộc khoa Nội tổng quát.

Các hồ sơ được truy cập gồm BN01, BN03, BN05 và BN04.

Kết quả truy vấn chi tiết phù hợp với dữ liệu kiểm thử đã thiết kế.

## 6. Nhận xét và giới hạn

Kết quả cho thấy việc kết hợp nhật ký truy cập với thông tin nhân viên và bệnh nhân có thể hỗ trợ phát hiện các lượt truy cập ngoài khoa, góp phần bảo vệ tính bí mật (Confidentiality) của hồ sơ bệnh án.

Tuy nhiên, truy cập ngoài khoa không đồng nghĩa với hành vi vi phạm đã được xác nhận. Cần xem xét thêm quyền hạn, mục đích truy cập và bối cảnh nghiệp vụ.

Trường patient_id được bổ sung vào nhật ký giả lập để phục vụ kiểm thử. Nếu nhật ký thực tế chỉ chứa tài khoản và thời điểm truy cập thì không đủ thông tin để thực hiện truy vấn này.

Toàn bộ dữ liệu được sử dụng là dữ liệu giả lập, không chứa thông tin bệnh nhân thật. Kết quả không chứng minh rằng dữ liệu bệnh án đã bị sao chép hoặc rò rỉ.