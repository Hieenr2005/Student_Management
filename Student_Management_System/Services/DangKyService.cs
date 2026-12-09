using System;
using System.Collections.Generic;
using System.Data;
using System.Data.Entity;
using System.Data.Entity.Core;
using System.Data.Entity.Infrastructure;
using System.Linq;
using Student_Management_System.Data;
using Student_Management_System.Models;
using Student_Management_System.ViewModels;

namespace Student_Management_System.Services
{
    public class DangKyService
    {
        public List<LopHocPhanItem> GetLopDangMo(int studentId)
        {
            return new LopHocPhanService().GetAll(studentId);
        }

        public LopDaDangKyViewModel GetLopDaDangKy(int studentId)
        {
            using (var db = new AppDbContext())
            {
                var lops = db.DangKyHocPhans.AsNoTracking()
                    .Where(d => d.StudentId == studentId)
                    .OrderBy(d => d.ClassId)
                    .Select(d => new LopDaDangKyItem
                    {
                        ClassId = d.ClassId,
                        TenMon = d.LopHocPhan.TenMon,
                        SoTinChi = d.LopHocPhan.SoTinChi,
                        ThoiGianHoc = d.LopHocPhan.ThoiGianHoc,
                        TenGV = d.LopHocPhan.GiangVien.TenGV,
                        NgayDangKy = d.NgayDangKy
                    })
                    .ToList();
                return new LopDaDangKyViewModel { Lops = lops };
            }
        }

        // Kiểm tra sĩ số và INSERT trong cùng một transaction Serializable để không vượt sĩ số
        // khi nhiều sinh viên cùng đăng ký chỗ cuối.
        public ServiceResult Register(int studentId, int classId)
        {
            try
            {
                using (var db = new AppDbContext())
                using (var tx = db.Database.BeginTransaction(IsolationLevel.Serializable))
                {
                    var lop = db.LopHocPhans.Find(classId);
                    if (lop == null)
                    {
                        return ServiceResult.Fail("Không tìm thấy lớp học phần.");
                    }
                    if (!db.SinhViens.Any(s => s.StudentId == studentId))
                    {
                        return ServiceResult.Fail("Tài khoản không còn tồn tại.");
                    }
                    if (db.DangKyHocPhans.Any(d => d.StudentId == studentId && d.ClassId == classId))
                    {
                        return ServiceResult.Fail("Bạn đã đăng ký lớp này rồi.");
                    }
                    if (db.DangKyHocPhans.Count(d => d.ClassId == classId) >= lop.SiSoToiDa)
                    {
                        return ServiceResult.Fail(string.Format("Lớp {0} đã đầy.", lop.TenMon));
                    }

                    db.DangKyHocPhans.Add(new DangKyHocPhan
                    {
                        StudentId = studentId,
                        ClassId = classId,
                        NgayDangKy = DateTime.Now
                    });
                    db.SaveChanges();
                    tx.Commit();
                    return ServiceResult.Ok(string.Format("Đăng ký lớp {0} thành công.", lop.TenMon));
                }
            }
            catch (Exception ex) when (ex is DbUpdateException || ex is EntityException)
            {
                // Deadlock/xung đột khi tranh chỗ: transaction đã rollback.
                return ServiceResult.Fail("Hệ thống đang bận, vui lòng thử lại.");
            }
        }

        public ServiceResult Cancel(int studentId, int classId)
        {
            using (var db = new AppDbContext())
            {
                var dangKy = db.DangKyHocPhans
                    .Include(d => d.LopHocPhan)
                    .FirstOrDefault(d => d.StudentId == studentId && d.ClassId == classId);
                if (dangKy == null)
                {
                    return ServiceResult.Fail("Bạn chưa đăng ký lớp này.");
                }

                var tenMon = dangKy.LopHocPhan.TenMon;
                db.DangKyHocPhans.Remove(dangKy);
                db.SaveChanges();
                return ServiceResult.Ok(string.Format("Đã hủy đăng ký lớp {0}.", tenMon));
            }
        }
    }
}
