-- Schema CSDL Quản lý Sinh viên (nguồn chuẩn, không tự ý đổi bảng/cột).
-- Chạy trên CSDL trống:
--   sqlcmd -S ".\SQL2022" -E -C -f 65001 -d QuanLySinhVien -i Database\01_schema.sql

CREATE TABLE GiangVien (
    GiangVienId   INT PRIMARY KEY,
    TenGV         NVARCHAR(100) NOT NULL,
    Email         VARCHAR(100),
    SoDT          VARCHAR(15)
);

CREATE TABLE SinhVien (
    StudentId     INT PRIMARY KEY,
    TenSV         NVARCHAR(100) NOT NULL,
    Khoa          NVARCHAR(10),
    Gender        NVARCHAR(10),
    SoDT          VARCHAR(15),
    Email         VARCHAR(100)
);

CREATE TABLE LopHocPhan (
    ClassId       INT PRIMARY KEY,
    TenMon        NVARCHAR(100) NOT NULL,
    SoTinChi      TINYINT NOT NULL,
    ThoiGianHoc   NVARCHAR(100),
    SiSoToiDa     INT NOT NULL DEFAULT 50,
    GiangVienId   INT REFERENCES GiangVien(GiangVienId)
);

-- Bảng trung gian (nhiều - nhiều)
CREATE TABLE DangKyHocPhan (
    StudentId     INT NOT NULL REFERENCES SinhVien(StudentId) ON DELETE CASCADE,
    ClassId       INT NOT NULL REFERENCES LopHocPhan(ClassId),
    NgayDangKy    DATETIME DEFAULT GETDATE(),
    PRIMARY KEY (StudentId, ClassId)
);

CREATE TABLE TaiKhoan (
    Username      VARCHAR(50) PRIMARY KEY,
    MatKhau       VARCHAR(255) NOT NULL,       -- lưu dạng đã băm
    VaiTro        VARCHAR(10) NOT NULL CHECK (VaiTro IN ('Admin', 'SinhVien')),
    StudentId     INT NULL REFERENCES SinhVien(StudentId) ON DELETE CASCADE
);
