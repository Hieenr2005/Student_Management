using Microsoft.VisualStudio.TestTools.UnitTesting;
using Student_Management_System.Services;

namespace Student_Management_System.Tests
{
    // DangKyService.Register, V(G) = 6.
    [TestClass]
    public class RegisterTests
    {
        public TestContext TestContext { get; set; }

        private readonly DangKyService _service = new DangKyService();

        [TestInitialize]
        public void Setup()
        {
            TestDatabase.Reset();
        }

        private ServiceResult Register(string testCase, int studentId, int classId)
        {
            var result = _service.Register(studentId, classId);
            TestContext.WriteLine("ACTUAL|{0}|Success = {1}; “{2}”", testCase, result.Success ? "true" : "false", result.Message);
            return result;
        }

        [TestMethod]
        public void TC01_LopKhongTonTai()
        {
            var result = Register("TC01", 2210001, 999);

            Assert.IsFalse(result.Success);
            Assert.AreEqual("Không tìm thấy lớp học phần.", result.Message);
        }

        [TestMethod]
        public void TC02_SinhVienKhongTonTai()
        {
            var result = Register("TC02", 9999999, 101);

            Assert.IsFalse(result.Success);
            Assert.AreEqual("Tài khoản không còn tồn tại.", result.Message);
        }

        [TestMethod]
        public void TC03_DangKyTrung()
        {
            var result = Register("TC03", 2210001, 101);

            Assert.IsFalse(result.Success);
            Assert.AreEqual("Bạn đã đăng ký lớp này rồi.", result.Message);
        }

        [TestMethod]
        public void TC04_LopDaDay()
        {
            Assert.IsTrue(_service.Register(2210001, 106).Success, "Chuẩn bị: lấp chỗ cuối của lớp 106.");

            var result = Register("TC04", 2210002, 106);

            Assert.IsFalse(result.Success);
            Assert.AreEqual("Lớp Tiếng Anh chuyên ngành đã đầy.", result.Message);
            Assert.AreEqual(3, TestDatabase.Count("DangKyHocPhan WHERE ClassId = 106"));
        }

        [TestMethod]
        public void TC05_DangKyThanhCong()
        {
            var result = Register("TC05", 2210005, 103);

            Assert.IsTrue(result.Success);
            Assert.AreEqual("Đăng ký lớp Kiểm thử phần mềm thành công.", result.Message);
            Assert.AreEqual(1, TestDatabase.Count("DangKyHocPhan WHERE StudentId = 2210005 AND ClassId = 103"));
        }

        [TestMethod]
        public void TC06_LoiKhiGhiCsdl()
        {
            TestDatabase.Execute("CREATE TRIGGER trg_TestLoiDK ON DangKyHocPhan AFTER INSERT AS THROW 50000, N'Loi gia lap', 1;");

            var result = Register("TC06", 2210006, 103);

            Assert.IsFalse(result.Success);
            Assert.AreEqual("Hệ thống đang bận, vui lòng thử lại.", result.Message);
            Assert.AreEqual(0, TestDatabase.Count("DangKyHocPhan WHERE StudentId = 2210006"));
        }
    }
}
