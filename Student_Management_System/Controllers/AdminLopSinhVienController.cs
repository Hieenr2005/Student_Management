using System.Web.Mvc;
using Student_Management_System.Models;
using Student_Management_System.Services;

namespace Student_Management_System.Controllers
{
    [Authorize(Roles = TaiKhoan.RoleAdmin)]
    public class AdminLopSinhVienController : Controller
    {
        private readonly LopHocPhanService _service = new LopHocPhanService();

        public ActionResult Index(int id)
        {
            var model = _service.GetLopSinhVien(id);
            if (model == null)
            {
                TempData["Error"] = "Không tìm thấy lớp học phần.";
                return RedirectToAction("Index", "AdminLopHocPhan");
            }
            return View(model);
        }
    }
}
