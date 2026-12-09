-- Dữ liệu mẫu. Chạy sau 01_schema.sql, trên CSDL trống:
--   sqlcmd -S ".\SQL2022" -E -C -f 65001 -d QuanLySinhVien -i Database\02_seed.sql
-- Tài khoản: admin / admin123; sinh viên: <mã sinh viên> / 123456 (ví dụ 2210001 / 123456).

INSERT INTO GiangVien (GiangVienId, TenGV, Email, SoDT) VALUES
(1, N'Nguyễn Thị Hương', 'huong.nt@truong.edu.vn', '0901000001'),
(2, N'Trần Văn Minh',    'minh.tv@truong.edu.vn',  '0901000002'),
(3, N'Lê Thị Thu',       'thu.lt@truong.edu.vn',   '0901000003');

-- Lớp 106 có sĩ số tối đa 3 và đã có 2 sinh viên đăng ký: còn đúng 1 chỗ.
INSERT INTO LopHocPhan (ClassId, TenMon, SoTinChi, ThoiGianHoc, SiSoToiDa, GiangVienId) VALUES
(101, N'Lập trình C#',           3, N'Thứ 2, tiết 1-3', 40, 1),
(102, N'Cơ sở dữ liệu',          3, N'Thứ 3, tiết 4-6', 40, 2),
(103, N'Kiểm thử phần mềm',      3, N'Thứ 4, tiết 1-3', 35, 3),
(104, N'Lập trình Web',          4, N'Thứ 5, tiết 7-10', 45, 1),
(105, N'Nguyên lý kế toán',      2, N'Thứ 6, tiết 1-2', 50, 2),
(106, N'Tiếng Anh chuyên ngành', 2, N'Thứ 7, tiết 4-5', 3, 3);

INSERT INTO SinhVien (StudentId, TenSV, Khoa, Gender, SoDT, Email) VALUES
(2210001, N'Nguyễn Văn An', N'CNTT', N'Nam', '0912000001', '2210001@sv.truong.edu.vn'),
(2210002, N'Trần Thị Bình', N'CNTT', N'Nữ', '0912000002', '2210002@sv.truong.edu.vn'),
(2210003, N'Lê Hoàng Cường', N'CNTT', N'Nam', '0912000003', '2210003@sv.truong.edu.vn'),
(2210004, N'Phạm Thị Dung', N'CNTT', N'Nữ', '0912000004', '2210004@sv.truong.edu.vn'),
(2210005, N'Hoàng Minh Đức', N'CNTT', N'Nam', '0912000005', '2210005@sv.truong.edu.vn'),
(2210006, N'Vũ Thị Giang', N'CNTT', N'Nữ', '0912000006', '2210006@sv.truong.edu.vn'),
(2210007, N'Đặng Quốc Huy', N'CNTT', N'Nam', '0912000007', '2210007@sv.truong.edu.vn'),
(2210008, N'Bùi Thị Hoa', N'KT', N'Nữ', '0912000008', '2210008@sv.truong.edu.vn'),
(2210009, N'Đỗ Văn Khánh', N'KT', N'Nam', '0912000009', '2210009@sv.truong.edu.vn'),
(2210010, N'Ngô Thị Lan', N'KT', N'Nữ', '0912000010', '2210010@sv.truong.edu.vn'),
(2210011, N'Dương Minh Long', N'KT', N'Nam', '0912000011', '2210011@sv.truong.edu.vn'),
(2210012, N'Lý Thị Mai', N'KT', N'Nữ', '0912000012', '2210012@sv.truong.edu.vn'),
(2210013, N'Phan Văn Nam', N'KT', N'Nam', '0912000013', '2210013@sv.truong.edu.vn'),
(2210014, N'Trịnh Thị Oanh', N'NN', N'Nữ', '0912000014', '2210014@sv.truong.edu.vn'),
(2210015, N'Võ Thanh Phong', N'NN', N'Nam', '0912000015', '2210015@sv.truong.edu.vn'),
(2210016, N'Đinh Thị Quỳnh', N'NN', N'Nữ', '0912000016', '2210016@sv.truong.edu.vn'),
(2210017, N'Hồ Văn Sơn', N'NN', N'Nam', '0912000017', '2210017@sv.truong.edu.vn'),
(2210018, N'Mai Thị Thảo', N'NN', N'Nữ', '0912000018', '2210018@sv.truong.edu.vn'),
(2210019, N'Tạ Quang Vinh', N'NN', N'Nam', '0912000019', '2210019@sv.truong.edu.vn'),
(2210020, N'Cao Thị Yến', N'NN', N'Nữ', '0912000020', '2210020@sv.truong.edu.vn');

INSERT INTO TaiKhoan (Username, MatKhau, VaiTro, StudentId) VALUES
('admin', '10000.IzNYED5iZ/SdMFMYvghCOw==.gGl/5FEsroCWLuHx5xgiP4oozsNoLWv5HBpwkuXyELQ=', 'Admin', NULL),
('2210001', '10000.h1Of4XmtEEbN6HJpgmeGvg==.vfKriVBMfhHtTqguGqx952TsNIvydyMUHbB1Jyawv88=', 'SinhVien', 2210001),
('2210002', '10000.wabGINcnjSZpzUty0gb1pw==.Y+a2yWPjm8hUCvS+c6MSyfXHZyeEqskuStSx4wN7hrQ=', 'SinhVien', 2210002),
('2210003', '10000.58Qp0Mh1hbbV2zgSYrcKvQ==.zrCQWXh8U83wyYSHvzIELVW2dqVUG2atzg+zOVp6tSY=', 'SinhVien', 2210003),
('2210004', '10000.HRJOSrxTTKGeWPO0Iy94Wg==.C3Y1EADewJgSqaI2lnXeBCgKS+v9X8tA7CtALOmIE8k=', 'SinhVien', 2210004),
('2210005', '10000.80T40H4XKkIN+81TaYqYGA==.hMYjhSG36o2PC/xNymaZ7uMVSivb9CdmQxgZ+EHj3fg=', 'SinhVien', 2210005),
('2210006', '10000.zgGa33DFz5noL9lpglwmTg==.E6U6NgeHceN9ANMd976XK1k+TWgyFaz+F9dtolIiZ/o=', 'SinhVien', 2210006),
('2210007', '10000.fxZ09O47qzZ+YACwTiiQeQ==.vZpE0sgDjDM03kcSdufg/+O4lIS+Ey0NpGoiogMivzA=', 'SinhVien', 2210007),
('2210008', '10000.NIMiOZtRgK6SsgyhhQlm6A==.CRcBHk2ODAEjtoUGxVl0TbrqBp9CUYWFVJO+vgPIGr8=', 'SinhVien', 2210008),
('2210009', '10000.uhHcPpMRZcKbq91ltbjqmw==.sPd5tyh0zOJvDNb/695TEggrMs9cE5RkV6Pmv7MpKOs=', 'SinhVien', 2210009),
('2210010', '10000.byeHs3059qnSHUAD8PrBIw==.DZyWMiuOb6JW1zKMNVm7HSISnARoHTSEZWjq4Ld7K50=', 'SinhVien', 2210010),
('2210011', '10000.QTJLvcvbo2PAVhMOGkHXkg==.FXPuASKzQajUv2GWzvqRtaplc+b0Wi71Ae9TUhznlA4=', 'SinhVien', 2210011),
('2210012', '10000.+mYWwCoFWlCAGo+z3todBQ==.CMQoiHnUu0wKKTw4MF0X/lIkFITcWgQzHGCt75MM+/U=', 'SinhVien', 2210012),
('2210013', '10000.I+AWSJFXHIfCBEyU1+3vHw==.ohCeM9LNcyuHcvkK/nFN+ma9GF24MKzMjg3NMhNU0lg=', 'SinhVien', 2210013),
('2210014', '10000.y0pz/cLXD4t+Y+JP8ALhMg==.ftnp+2cuYlUfmkaDFTze6bvXJJJH/JRCXkBA8bP6kyc=', 'SinhVien', 2210014),
('2210015', '10000.N7OSu+8qwrUkTV//3Rs4JA==.lD6+hNm9yE7F8c3pkFe8a/Mx8OimAW2CCnOBkIhpxzY=', 'SinhVien', 2210015),
('2210016', '10000.apnpa1FJ/xAM/GjoBLsGOw==.BXJsZV5aObPXUl09Ec1veh3D02GtEtux1iUiYmI/AEA=', 'SinhVien', 2210016),
('2210017', '10000.inq/VJtPHgiWzdCRlXohzQ==.OTNtMKTd0QyKGDrLAOc0/xOZC/H/TTUL1TVdX+rt9Ic=', 'SinhVien', 2210017),
('2210018', '10000.Z/9EBBNmN9Us9z/dXoLWXQ==.Fgq8vDWGnW2P6wViIJn96wWPxXaIAsqQVlK345FQwp0=', 'SinhVien', 2210018),
('2210019', '10000.fsqEa+DZcaMGhWEBxng7SA==.8yRIZMTIHNWZJA0Mewc5iv9syb/+J4H9i8b2RKlJwrE=', 'SinhVien', 2210019),
('2210020', '10000.EFA0FRsnu8O1qC5fsUqHKw==.OIOTULKbhMc6eN2t4Qhxy2NB7S2WEJFZI70AEsOhaYo=', 'SinhVien', 2210020);

INSERT INTO DangKyHocPhan (StudentId, ClassId) VALUES
(2210001, 101), (2210001, 102),
(2210002, 101), (2210002, 103),
(2210003, 104),
(2210008, 105), (2210009, 105),
(2210014, 106), (2210015, 106);
