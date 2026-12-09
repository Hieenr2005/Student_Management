using System.Web.Mvc;
using Student_Management_System.Mock;
using Student_Management_System.ViewModels;

namespace Student_Management_System.Controllers
{
    public class HoSoController : Controller
    {
        public ActionResult Index()
        {
            return View(MockData.HoSo()); // TODO-BACKEND
        }

        public ActionResult Edit()
        {
            return View(MockData.HoSo()); // TODO-BACKEND
        }

        [HttpPost, ValidateAntiForgeryToken]
        public ActionResult Edit([Bind(Include = "SoDT,Email")] HoSoViewModel model)
        {
            if (!ModelState.IsValid)
            {
                var hoSo = MockData.HoSo(); // TODO-BACKEND
                model.StudentId = hoSo.StudentId;
                model.TenSV = hoSo.TenSV;
                model.Khoa = hoSo.Khoa;
                model.Gender = hoSo.Gender;
                return View(model);
            }

            // TODO-BACKEND: cập nhật SoDT, Email
            TempData["Success"] = "Cập nhật hồ sơ thành công.";
            return RedirectToAction("Index");
        }
    }
}
