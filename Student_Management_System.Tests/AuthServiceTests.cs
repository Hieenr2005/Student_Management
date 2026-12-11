using System.Security.Claims;
using Microsoft.VisualStudio.TestTools.UnitTesting;
using Student_Management_System.Services;

namespace Student_Management_System.Tests
{
    // AuthService.Login, V(G) = 4.
    [TestClass]
    public class AuthServiceTests
    {
        public TestContext TestContext { get; set; }

        private readonly AuthService _service = new AuthService();

        [TestInitialize]
        public void Setup()
        {
            TestDatabase.Reset();
        }

        private ClaimsIdentity Login(string testCase, string username, string password)
        {
            var identity = _service.Login(username, password);
            var actual = "null";
            if (identity != null)
            {
                var studentId = identity.FindFirst("StudentId");
                actual = "Name = " + identity.Name
                         + "; Role = " + identity.FindFirst(ClaimTypes.Role).Value
                         + "; " + (studentId == null ? "không có StudentId" : "StudentId = " + studentId.Value);
            }
            TestContext.WriteLine("ACTUAL|{0}|{1}", testCase, actual);
            return identity;
        }

        [TestMethod]
        public void TC21_TenDangNhapNull()
        {
            Assert.IsNull(Login("TC21", null, "123456"));
        }

        [TestMethod]
        public void TC22_KhongCoTaiKhoan()
        {
            Assert.IsNull(Login("TC22", "khongton tai", "123456"));
        }

        [TestMethod]
        public void TC23_SaiMatKhau()
        {
            Assert.IsNull(Login("TC23", "admin", "sai-mat-khau"));
        }

        [TestMethod]
        public void TC24_DangNhapAdmin()
        {
            var identity = Login("TC24", "admin", "admin123");

            Assert.IsNotNull(identity);
            Assert.IsTrue(identity.HasClaim(ClaimTypes.Role, "Admin"));
            Assert.IsNull(identity.FindFirst("StudentId"));
        }

        [TestMethod]
        public void TC25_DangNhapSinhVien()
        {
            var identity = Login("TC25", "  2210001  ", "123456");

            Assert.IsNotNull(identity);
            Assert.AreEqual("2210001", identity.Name);
            Assert.IsTrue(identity.HasClaim(ClaimTypes.Role, "SinhVien"));
            Assert.AreEqual("2210001", identity.FindFirst("StudentId").Value);
        }
    }
}
