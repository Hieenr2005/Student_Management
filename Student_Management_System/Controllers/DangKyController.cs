using System.Web.Mvc;
using Student_Management_System.Mock;

namespace Student_Management_System.Controllers
{
    public class DangKyController : Controller
    {
        public ActionResult Index()
        {
            return View(MockData.Lops()); // TODO-BACKEND
        }

        [HttpPost, ValidateAntiForgeryToken]
        public ActionResult Register(int classId)
        {
            // TODO-BACKEND: kiểm tra sĩ số và đăng ký trong transaction Serializable
            TempData["Success"] = string.Format("Đăng ký lớp {0} thành công.", classId);
            return RedirectToAction("Index");
        }

        public ActionResult DaDangKy()
        {
            return View(MockData.LopDaDangKy()); // TODO-BACKEND
        }

        [HttpPost, ValidateAntiForgeryToken]
        public ActionResult Cancel(int classId)
        {
            // TODO-BACKEND: hủy đăng ký
            TempData["Success"] = string.Format("Đã hủy đăng ký lớp {0}.", classId);
            return RedirectToAction("DaDangKy");
        }
    }
}
