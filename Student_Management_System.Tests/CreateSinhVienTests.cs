using Microsoft.VisualStudio.TestTools.UnitTesting;
using Student_Management_System.Services;
using Student_Management_System.ViewModels;

namespace Student_Management_System.Tests
{
    // SinhVienService.Create, V(G) = 4.
    [TestClass]
    public class CreateSinhVienTests
    {
        public TestContext TestContext { get; set; }

        private readonly SinhVienService _service = new SinhVienService();

        [TestInitialize]
        public void Setup()
        {
            TestDatabase.Reset();
        }

        private ServiceResult Create(string testCase, int studentId)
        {
            var result = _service.Create(new SinhVienCreateViewModel
            {
                StudentId = studentId,
                TenSV = "Nguyễn Văn Test",
                MatKhau = "123456"
            });
            TestContext.WriteLine("ACTUAL|{0}|Success = {1}; “{2}”", testCase, result.Success ? "true" : "false", result.Message);
            return result;
        }

        [TestMethod]
        public void TC07_TrungMaSinhVien()
        {
            var result = Create("TC07", 2210001);

            Assert.IsFalse(result.Success);
            Assert.AreEqual("Mã sinh viên đã tồn tại.", result.Message);
        }

        [TestMethod]
        public void TC08_TrungTenDangNhap()
        {
            TestDatabase.Execute("INSERT INTO TaiKhoan (Username, MatKhau, VaiTro, StudentId) VALUES ('2210098', 'x', 'SinhVien', NULL);");

            var result = Create("TC08", 2210098);

            Assert.IsFalse(result.Success);
            Assert.AreEqual("Tên đăng nhập 2210098 đã tồn tại.", result.Message);
            Assert.AreEqual(0, TestDatabase.Count("SinhVien WHERE StudentId = 2210098"));
        }

        [TestMethod]
        public void TC09_LoiKhiGhiCsdl()
        {
            TestDatabase.Execute("CREATE TRIGGER trg_TestLoiTK ON TaiKhoan AFTER INSERT AS THROW 50000, N'Loi gia lap', 1;");

            var result = Create("TC09", 2210097);

            Assert.IsFalse(result.Success);
            Assert.AreEqual("Không thể thêm sinh viên, vui lòng thử lại.", result.Message);
            Assert.AreEqual(0, TestDatabase.Count("SinhVien WHERE StudentId = 2210097"), "Phải rollback bản ghi SinhVien.");
        }

        [TestMethod]
        public void TC10_ThemThanhCong()
        {
            var result = Create("TC10", 2210099);

            Assert.IsTrue(result.Success);
            Assert.AreEqual("Đã thêm sinh viên 2210099 – Nguyễn Văn Test.", result.Message);
            Assert.AreEqual(1, TestDatabase.Count("SinhVien WHERE StudentId = 2210099"));
            Assert.AreEqual(1, TestDatabase.Count("TaiKhoan WHERE Username = '2210099'"));
        }
    }
}
