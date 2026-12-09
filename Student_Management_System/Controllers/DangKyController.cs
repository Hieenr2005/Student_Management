using System.Web.Mvc;
using Student_Management_System.Models;
using Student_Management_System.Services;

namespace Student_Management_System.Controllers
{
    [Authorize(Roles = TaiKhoan.RoleSinhVien)]
    public class DangKyController : Controller
    {
        private readonly DangKyService _service = new DangKyService();

        public ActionResult Index()
        {
            return View(_service.GetLopDangMo(CurrentUser.StudentId()));
        }

        [HttpPost, ValidateAntiForgeryToken]
        public ActionResult Register(int classId)
        {
            var result = _service.Register(CurrentUser.StudentId(), classId);
            TempData[result.Success ? "Success" : "Error"] = result.Message;
            return RedirectToAction("Index");
        }

        public ActionResult DaDangKy()
        {
            return View(_service.GetLopDaDangKy(CurrentUser.StudentId()));
        }

        [HttpPost, ValidateAntiForgeryToken]
        public ActionResult Cancel(int classId)
        {
            var result = _service.Cancel(CurrentUser.StudentId(), classId);
            TempData[result.Success ? "Success" : "Error"] = result.Message;
            return RedirectToAction("DaDangKy");
        }
    }
}
