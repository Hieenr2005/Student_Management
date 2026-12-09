using System.Data.Entity;
using System.Data.Entity.Infrastructure;
using System.Linq;
using Student_Management_System.Data;
using Student_Management_System.Models;
using Student_Management_System.ViewModels;

namespace Student_Management_System.Services
{
    public class SinhVienService
    {
        public SinhVienListViewModel Search(string keyword)
        {
            keyword = (keyword ?? "").Trim();
            using (var db = new AppDbContext())
            {
                IQueryable<SinhVien> query = db.SinhViens.AsNoTracking();
                if (keyword.Length > 0)
                {
                    query = query.Where(x => x.StudentId.ToString().Contains(keyword)
                                          || x.TenSV.Contains(keyword)
                                          || x.Khoa.Contains(keyword));
                }

                var sinhViens = query
                    .OrderBy(x => x.StudentId)
                    .Select(x => new SinhVienItem
                    {
                        StudentId = x.StudentId,
                        TenSV = x.TenSV,
                        Khoa = x.Khoa,
                        Gender = x.Gender,
                        SoDT = x.SoDT,
                        Email = x.Email
                    })
                    .ToList();

                return new SinhVienListViewModel { Keyword = keyword, SinhViens = sinhViens };
            }
        }

        public SinhVienFormViewModel GetForm(int id)
        {
            using (var db = new AppDbContext())
            {
                return db.SinhViens.AsNoTracking()
                    .Where(x => x.StudentId == id)
                    .Select(x => new SinhVienFormViewModel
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

        // Tạo SinhVien và TaiKhoan (tên đăng nhập = mã SV) trong cùng một transaction.
        public ServiceResult Create(SinhVienCreateViewModel model)
        {
            var id = model.StudentId.Value;
            var username = id.ToString();

            using (var db = new AppDbContext())
            using (var tx = db.Database.BeginTransaction())
            {
                if (db.SinhViens.Any(x => x.StudentId == id))
                {
                    return ServiceResult.Fail("Mã sinh viên đã tồn tại.");
                }
                if (db.TaiKhoans.Any(x => x.Username == username))
                {
                    return ServiceResult.Fail(string.Format("Tên đăng nhập {0} đã tồn tại.", username));
                }

                try
                {
                    db.SinhViens.Add(new SinhVien
                    {
                        StudentId = id,
                        TenSV = model.TenSV.Trim(),
                        Khoa = model.Khoa,
                        Gender = model.Gender,
                        SoDT = model.SoDT,
                        Email = model.Email
                    });
                    db.SaveChanges();

                    db.TaiKhoans.Add(new TaiKhoan
                    {
                        Username = username,
                        MatKhau = PasswordHasher.Hash(model.MatKhau),
                        VaiTro = TaiKhoan.RoleSinhVien,
                        StudentId = id
                    });
                    db.SaveChanges();

                    tx.Commit();
                }
                catch (DbUpdateException)
                {
                    return ServiceResult.Fail("Không thể thêm sinh viên, vui lòng thử lại.");
                }
            }

            return ServiceResult.Ok(string.Format("Đã thêm sinh viên {0} – {1}.", id, model.TenSV.Trim()));
        }

        public ServiceResult Update(int id, SinhVienFormViewModel model)
        {
            using (var db = new AppDbContext())
            {
                var sinhVien = db.SinhViens.Find(id);
                if (sinhVien == null)
                {
                    return ServiceResult.Fail("Không tìm thấy sinh viên.");
                }

                sinhVien.TenSV = model.TenSV.Trim();
                sinhVien.Khoa = model.Khoa;
                sinhVien.Gender = model.Gender;
                sinhVien.SoDT = model.SoDT;
                sinhVien.Email = model.Email;
                db.SaveChanges();
                return ServiceResult.Ok(string.Format("Đã cập nhật sinh viên {0}.", id));
            }
        }

        // CSDL tự xóa TaiKhoan và DangKyHocPhan của sinh viên (ON DELETE CASCADE).
        public ServiceResult Delete(int id)
        {
            using (var db = new AppDbContext())
            {
                var sinhVien = db.SinhViens.Find(id);
                if (sinhVien == null)
                {
                    return ServiceResult.Fail("Không tìm thấy sinh viên.");
                }

                db.SinhViens.Remove(sinhVien);
                db.SaveChanges();
                return ServiceResult.Ok(string.Format("Đã xóa sinh viên {0}.", id));
            }
        }
    }
}
