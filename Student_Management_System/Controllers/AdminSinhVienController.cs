using System.Web.Mvc;
using Student_Management_System.Mock;
using Student_Management_System.ViewModels;

namespace Student_Management_System.Controllers
{
    public class AdminSinhVienController : Controller
    {
        public ActionResult Index(string keyword)
        {
            return View(MockData.TimSinhVien(keyword)); // TODO-BACKEND
        }

        public ActionResult Create()
        {
            return View(new SinhVienCreateViewModel());
        }

        [HttpPost, ValidateAntiForgeryToken]
        public ActionResult Create(SinhVienCreateViewModel model)
        {
            if (!ModelState.IsValid)
            {
                return View(model);
            }

            // TODO-BACKEND: tạo SinhVien và TaiKhoan trong một transaction
            TempData["Success"] = string.Format("Đã thêm sinh viên {0} – {1}.", model.StudentId, model.TenSV);
            return RedirectToAction("Index");
        }

        public ActionResult Edit(int id)
        {
            var model = MockData.SinhVienForm(id); // TODO-BACKEND
            if (model == null)
            {
                TempData["Error"] = "Không tìm thấy sinh viên.";
                return RedirectToAction("Index");
            }
            return View(model);
        }

        [HttpPost, ValidateAntiForgeryToken]
        public ActionResult Edit(int id, SinhVienFormViewModel model)
        {
            model.StudentId = id;
            if (!ModelState.IsValid)
            {
                return View(model);
            }

            // TODO-BACKEND: cập nhật sinh viên
            TempData["Success"] = string.Format("Đã cập nhật sinh viên {0}.", id);
            return RedirectToAction("Index");
        }

        [HttpPost, ValidateAntiForgeryToken]
        public ActionResult Delete(int id)
        {
            // TODO-BACKEND: xóa sinh viên
            TempData["Success"] = string.Format("Đã xóa sinh viên {0}.", id);
            return RedirectToAction("Index");
        }
    }
}
