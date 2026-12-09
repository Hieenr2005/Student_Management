using System.Web.Mvc;
using Student_Management_System.Mock;

namespace Student_Management_System.Controllers
{
    public class AdminLopSinhVienController : Controller
    {
        public ActionResult Index(int id)
        {
            var model = MockData.LopSinhVien(id); // TODO-BACKEND
            if (model == null)
            {
                TempData["Error"] = "Không tìm thấy lớp học phần.";
                return RedirectToAction("Index", "AdminLopHocPhan");
            }
            return View(model);
        }
    }
}
