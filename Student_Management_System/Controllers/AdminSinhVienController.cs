using System.Web.Mvc;
using Student_Management_System.Models;
using Student_Management_System.Services;
using Student_Management_System.ViewModels;

namespace Student_Management_System.Controllers
{
    [Authorize(Roles = TaiKhoan.RoleAdmin)]
    public class AdminSinhVienController : Controller
    {
        private readonly SinhVienService _service = new SinhVienService();

        public ActionResult Index(string keyword)
        {
            return View(_service.Search(keyword));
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

            var result = _service.Create(model);
            if (!result.Success)
            {
                ModelState.AddModelError("", result.Message);
                return View(model);
            }

            TempData["Success"] = result.Message;
            return RedirectToAction("Index");
        }

        public ActionResult Edit(int id)
        {
            var model = _service.GetForm(id);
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

            var result = _service.Update(id, model);
            TempData[result.Success ? "Success" : "Error"] = result.Message;
            return RedirectToAction("Index");
        }

        [HttpPost, ValidateAntiForgeryToken]
        public ActionResult Delete(int id)
        {
            var result = _service.Delete(id);
            TempData[result.Success ? "Success" : "Error"] = result.Message;
            return RedirectToAction("Index");
        }
    }
}
