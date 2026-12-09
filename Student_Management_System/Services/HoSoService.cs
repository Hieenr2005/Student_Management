using System.Data.Entity;
using System.Linq;
using Student_Management_System.Data;
using Student_Management_System.ViewModels;

namespace Student_Management_System.Services
{
    public class HoSoService
    {
        public HoSoViewModel GetHoSo(int studentId)
        {
            using (var db = new AppDbContext())
            {
                return db.SinhViens.AsNoTracking()
                    .Where(x => x.StudentId == studentId)
                    .Select(x => new HoSoViewModel
                    {
                        StudentId = x.StudentId,
                        TenSV = x.TenSV,
                        Khoa = x.Khoa,
                        Gender = x.Gender,
                        SoDT = x.SoDT,
                        Email = x.Email
                    })
                    .FirstOrDefault();
            }
        }

        // Sinh viên chỉ được sửa SoDT và Email của chính mình.
        public ServiceResult UpdateLienHe(int studentId, string soDT, string email)
        {
            using (var db = new AppDbContext())
            {
                var sinhVien = db.SinhViens.Find(studentId);
                if (sinhVien == null)
                {
                    return ServiceResult.Fail("Tài khoản không còn tồn tại.");
                }

                sinhVien.SoDT = soDT;
                sinhVien.Email = email;
                db.SaveChanges();
                return ServiceResult.Ok("Cập nhật hồ sơ thành công.");
            }
        }
    }
}
