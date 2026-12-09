using System.Collections.Generic;
using System.Data.Entity;
using System.Linq;
using Student_Management_System.Data;
using Student_Management_System.ViewModels;

namespace Student_Management_System.Services
{
    public class LopHocPhanService
    {
        // Danh sách lớp kèm số đã đăng ký; truyền studentId để đánh dấu lớp sinh viên đã đăng ký.
        public List<LopHocPhanItem> GetAll(int? studentId = null)
        {
            using (var db = new AppDbContext())
            {
                return db.LopHocPhans.AsNoTracking()
                    .OrderBy(l => l.ClassId)
                    .Select(l => new LopHocPhanItem
                    {
                        ClassId = l.ClassId,
                        TenMon = l.TenMon,
                        SoTinChi = l.SoTinChi,
                        ThoiGianHoc = l.ThoiGianHoc,
                        TenGV = l.GiangVien.TenGV,
                        SiSoToiDa = l.SiSoToiDa,
                        SoDaDangKy = db.DangKyHocPhans.Count(d => d.ClassId == l.ClassId),
                        DaDangKy = studentId != null
                                   && db.DangKyHocPhans.Any(d => d.ClassId == l.ClassId && d.StudentId == studentId)
                    })
                    .ToList();
            }
        }

        public LopSinhVienViewModel GetLopSinhVien(int classId)
        {
            using (var db = new AppDbContext())
            {
                var lop = db.LopHocPhans.AsNoTracking()
                    .Where(l => l.ClassId == classId)
                    .Select(l => new LopSinhVienViewModel
                    {
                        ClassId = l.ClassId,
                        TenMon = l.TenMon,
                        TenGV = l.GiangVien.TenGV,
                        SiSoToiDa = l.SiSoToiDa
                    })
                    .FirstOrDefault();
                if (lop == null)
                {
                    return null;
                }

                lop.SinhViens = db.DangKyHocPhans.AsNoTracking()
                    .Where(d => d.ClassId == classId)
                    .OrderBy(d => d.StudentId)
                    .Select(d => new SinhVienTrongLopItem
                    {
                        StudentId = d.StudentId,
                        TenSV = d.SinhVien.TenSV,
                        Khoa = d.SinhVien.Khoa,
                        Email = d.SinhVien.Email,
                        NgayDangKy = d.NgayDangKy
                    })
                    .ToList();
                lop.SoDaDangKy = lop.SinhViens.Count;
                return lop;
            }
        }
    }
}
