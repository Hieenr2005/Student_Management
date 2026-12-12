-- Snapshot chỉ đọc trạng thái CSDL QuanLySinhVien (dùng trước và sau khi kiểm thử).
-- sqlcmd -S ".\SQL2022" -E -C -f 65001 -d QuanLySinhVien -W -i db_snapshot.sql -o <file>
SET NOCOUNT ON;
SELECT GETDATE() AS ThoiDiem;
SELECT (SELECT COUNT(*) FROM SinhVien) AS SinhVien, (SELECT COUNT(*) FROM TaiKhoan) AS TaiKhoan,
       (SELECT COUNT(*) FROM LopHocPhan) AS LopHocPhan, (SELECT COUNT(*) FROM DangKyHocPhan) AS DangKyHocPhan,
       (SELECT COUNT(*) FROM GiangVien) AS GiangVien;
SELECT StudentId, TenSV, Khoa, Gender, SoDT, Email FROM SinhVien ORDER BY StudentId;
SELECT Username, VaiTro, StudentId FROM TaiKhoan ORDER BY Username;  -- không xuất cột MatKhau
SELECT l.ClassId, l.TenMon, l.SiSoToiDa, l.GiangVienId, (SELECT COUNT(*) FROM DangKyHocPhan d WHERE d.ClassId = l.ClassId) AS DaDangKy
FROM LopHocPhan l ORDER BY l.ClassId;
SELECT StudentId, ClassId FROM DangKyHocPhan ORDER BY ClassId, StudentId;
