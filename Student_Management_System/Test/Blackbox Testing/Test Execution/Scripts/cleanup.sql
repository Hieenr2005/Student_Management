-- Dọn dữ liệu do kiểm thử hộp đen tạo ra trên CSDL QuanLySinhVien (Test Plan mục 6.6).
-- Chỉ xóa/khôi phục dữ liệu kiểm thử; không đụng tới dữ liệu seed khác.
-- sqlcmd -S ".\SQL2022" -E -C -f 65001 -d QuanLySinhVien -i cleanup.sql
SET NOCOUNT ON;
BEGIN TRAN;

-- 1. Sinh viên kiểm thử (cascade xóa TaiKhoan và DangKyHocPhan của họ).
DELETE FROM SinhVien WHERE StudentId BETWEEN 9900000 AND 9900099 OR StudentId = 2147483647;
DELETE FROM TaiKhoan WHERE Username BETWEEN '9900000' AND '9900099';
DELETE FROM LopHocPhan WHERE ClassId = 9901;

-- 2. Đăng ký học phần: đưa về đúng 9 lượt của 02_seed.sql.
DECLARE @Seed TABLE (StudentId INT, ClassId INT);
INSERT INTO @Seed VALUES (2210001,101),(2210001,102),(2210002,101),(2210002,103),(2210003,104),
                         (2210008,105),(2210009,105),(2210014,106),(2210015,106);
DELETE d FROM DangKyHocPhan d
WHERE NOT EXISTS (SELECT 1 FROM @Seed s WHERE s.StudentId = d.StudentId AND s.ClassId = d.ClassId);
INSERT INTO DangKyHocPhan (StudentId, ClassId)
SELECT s.StudentId, s.ClassId FROM @Seed s
WHERE NOT EXISTS (SELECT 1 FROM DangKyHocPhan d WHERE d.StudentId = s.StudentId AND d.ClassId = s.ClassId);

-- 3. Hồ sơ đã sửa trong GR_09/GR_12.
UPDATE SinhVien SET SoDT = '0912000010', Email = '2210010@sv.truong.edu.vn' WHERE StudentId = 2210010;

COMMIT;
SELECT (SELECT COUNT(*) FROM SinhVien) AS SinhVien, (SELECT COUNT(*) FROM TaiKhoan) AS TaiKhoan,
       (SELECT COUNT(*) FROM LopHocPhan) AS LopHocPhan, (SELECT COUNT(*) FROM DangKyHocPhan) AS DangKyHocPhan;
