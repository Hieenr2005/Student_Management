using System;
using System.Collections.Generic;
using System.Linq;
using Student_Management_System.ViewModels;

namespace Student_Management_System.Mock
{
    // Dữ liệu giả cho giao diện ở P3; xóa cả thư mục Mock/ ở P6.
    public static class MockData
    {
        public static List<SinhVienItem> SinhViens()
        {
            return new List<SinhVienItem>
            {
                new SinhVienItem { StudentId = 2210001, TenSV = "Nguyễn Văn An", Khoa = "CNTT", Gender = "Nam", SoDT = "0912000001", Email = "2210001@sv.truong.edu.vn" },
                new SinhVienItem { StudentId = 2210002, TenSV = "Trần Thị Bình", Khoa = "CNTT", Gender = "Nữ", SoDT = "0912000002", Email = "2210002@sv.truong.edu.vn" },
                new SinhVienItem { StudentId = 2210008, TenSV = "Bùi Thị Hoa", Khoa = "KT", Gender = "Nữ", SoDT = "0912000008", Email = "2210008@sv.truong.edu.vn" }
            };
        }

        public static SinhVienListViewModel TimSinhVien(string keyword)
        {
            var list = SinhViens();
            if (!string.IsNullOrWhiteSpace(keyword))
            {
                list = list.Where(x => x.TenSV.Contains(keyword) || x.Khoa.Contains(keyword) || x.StudentId.ToString().Contains(keyword)).ToList();
            }
            return new SinhVienListViewModel { Keyword = keyword, SinhViens = list };
        }

        public static SinhVienFormViewModel SinhVienForm(int id)
        {
            var sv = SinhViens().FirstOrDefault(x => x.StudentId == id);
            if (sv == null)
            {
                return null;
            }
            return new SinhVienFormViewModel { StudentId = sv.StudentId, TenSV = sv.TenSV, Khoa = sv.Khoa, Gender = sv.Gender, SoDT = sv.SoDT, Email = sv.Email };
        }

        public static HoSoViewModel HoSo()
        {
            return new HoSoViewModel { StudentId = 2210001, TenSV = "Nguyễn Văn An", Khoa = "CNTT", Gender = "Nam", SoDT = "0912000001", Email = "2210001@sv.truong.edu.vn" };
        }

        public static List<LopHocPhanItem> Lops()
        {
            return new List<LopHocPhanItem>
            {
                new LopHocPhanItem { ClassId = 101, TenMon = "Lập trình C#", SoTinChi = 3, ThoiGianHoc = "Thứ 2, tiết 1-3", TenGV = "Nguyễn Thị Hương", SiSoToiDa = 40, SoDaDangKy = 2, DaDangKy = true },
                new LopHocPhanItem { ClassId = 104, TenMon = "Lập trình Web", SoTinChi = 4, ThoiGianHoc = "Thứ 5, tiết 7-10", TenGV = "Nguyễn Thị Hương", SiSoToiDa = 45, SoDaDangKy = 1 },
                new LopHocPhanItem { ClassId = 106, TenMon = "Tiếng Anh chuyên ngành", SoTinChi = 2, ThoiGianHoc = "Thứ 7, tiết 4-5", TenGV = "Lê Thị Thu", SiSoToiDa = 3, SoDaDangKy = 3 }
            };
        }

        public static LopDaDangKyViewModel LopDaDangKy()
        {
            return new LopDaDangKyViewModel
            {
                Lops = new List<LopDaDangKyItem>
                {
                    new LopDaDangKyItem { ClassId = 101, TenMon = "Lập trình C#", SoTinChi = 3, ThoiGianHoc = "Thứ 2, tiết 1-3", TenGV = "Nguyễn Thị Hương", NgayDangKy = DateTime.Now }
                }
            };
        }

        public static LopSinhVienViewModel LopSinhVien(int classId)
        {
            var lop = Lops().FirstOrDefault(x => x.ClassId == classId);
            if (lop == null)
            {
                return null;
            }
            return new LopSinhVienViewModel
            {
                ClassId = lop.ClassId,
                TenMon = lop.TenMon,
                TenGV = lop.TenGV,
                SiSoToiDa = lop.SiSoToiDa,
                SoDaDangKy = 2,
                SinhViens = new List<SinhVienTrongLopItem>
                {
                    new SinhVienTrongLopItem { StudentId = 2210001, TenSV = "Nguyễn Văn An", Khoa = "CNTT", Email = "2210001@sv.truong.edu.vn", NgayDangKy = DateTime.Now },
                    new SinhVienTrongLopItem { StudentId = 2210002, TenSV = "Trần Thị Bình", Khoa = "CNTT", Email = "2210002@sv.truong.edu.vn", NgayDangKy = DateTime.Now }
                }
            };
        }
    }
}
