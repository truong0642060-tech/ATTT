
USE hospital_security;

-- Detect cross-department access
SELECT
    l.log_id,
    u.user_id,
    u.full_name,
    u.role,
    u.department AS user_department,
    p.patient_id,
    p.department AS patient_department,
    l.access_time
FROM access_logs AS l
JOIN users AS u
    ON l.user_id = u.user_id
JOIN patients AS p
    ON l.patient_id = p.patient_id
WHERE u.department <> p.department
ORDER BY l.access_time;







-- Count suspicious accesses by employee
SELECT
    u.user_id,
    u.role,
    u.department,
    COUNT(*) AS suspicious_access_count
FROM access_logs AS l
JOIN users AS u
    ON l.user_id = u.user_id
JOIN patients AS p
    ON l.patient_id = p.patient_id
WHERE u.department <> p.department
GROUP BY
    u.user_id,
    u.role,
    u.department
ORDER BY suspicious_access_count DESC;