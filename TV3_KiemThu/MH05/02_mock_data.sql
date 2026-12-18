USE hospital_security;

-- 1. Insert simulated employees
INSERT INTO users
(user_id, full_name, role, department)
VALUES
('BS01', 'Doctor 01', 'Doctor', 'Cardiology'),
('BS02', 'Doctor 02', 'Doctor', 'Neurology'),
('BS03', 'Doctor 03', 'Doctor', 'Emergency'),
('DD01', 'Nurse 01', 'Nurse', 'Cardiology'),
('DD02', 'Nurse 02', 'Nurse', 'Surgery'),
('DD_DEMO_12', 'Nurse 12', 'Nurse', 'Internal Medicine');



-- 2. Insert simulated patients
INSERT INTO patients
(patient_id, full_name, department)
VALUES
('BN01', 'Patient 01', 'Cardiology'),
('BN02', 'Patient 02', 'Cardiology'),
('BN03', 'Patient 03', 'Neurology'),
('BN04', 'Patient 04', 'Neurology'),
('BN05', 'Patient 05', 'Surgery'),
('BN06', 'Patient 06', 'Internal Medicine'),
('BN07', 'Patient 07', 'Internal Medicine'),
('BN08', 'Patient 08', 'Emergency');



-- 3. Insert simulated access logs
INSERT INTO access_logs
(user_id, patient_id, access_time)
VALUES
('BS01', 'BN01', '2026-12-18 08:00:00'),
('BS01', 'BN02', '2026-12-18 08:05:00'),
('BS02', 'BN03', '2026-12-18 08:10:00'),
('BS02', 'BN04', '2026-12-18 08:15:00'),
('BS03', 'BN08', '2026-12-18 08:20:00'),
('DD01', 'BN01', '2026-12-18 08:25:00'),
('DD01', 'BN02', '2026-12-18 08:30:00'),
('DD02', 'BN05', '2026-12-18 08:35:00'),
('DD_DEMO_12', 'BN06', '2026-12-18 08:40:00'),
('DD_DEMO_12', 'BN07', '2026-12-18 08:45:00'),

-- Simulated suspicious accesses
('DD_DEMO_12', 'BN01', '2026-12-18 10:01:00'),
('DD_DEMO_12', 'BN03', '2026-12-18 10:02:00'),
('DD_DEMO_12', 'BN05', '2026-12-18 10:03:00'),
('DD_DEMO_12', 'BN04', '2026-12-18 10:04:00'),

-- Same-department accesses
('BS01', 'BN02', '2026-12-18 10:10:00'),
('DD02', 'BN05', '2026-12-18 10:15:00');