
CREATE DATABASE IF NOT EXISTS hospital_security
CHARACTER SET utf8mb4;

USE hospital_security;

-- Bảng nhân viên bệnh viện
CREATE TABLE IF NOT EXISTS users (
    user_id VARCHAR(30) PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    role VARCHAR(30) NOT NULL,
    department VARCHAR(100) NOT NULL
);

-- Bảng bệnh nhân
CREATE TABLE IF NOT EXISTS patients (
    patient_id VARCHAR(30) PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    department VARCHAR(100) NOT NULL
);

-- Bảng nhật ký truy cập
CREATE TABLE IF NOT EXISTS access_logs (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(30) NOT NULL,
    patient_id VARCHAR(30) NOT NULL,
    access_time DATETIME NOT NULL,

    FOREIGN KEY (user_id)
        REFERENCES users(user_id),

    FOREIGN KEY (patient_id)
        REFERENCES patients(patient_id)
);
