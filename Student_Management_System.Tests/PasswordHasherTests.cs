using System;
using Microsoft.VisualStudio.TestTools.UnitTesting;
using Student_Management_System.Services;

namespace Student_Management_System.Tests
{
    // PasswordHasher.Verify, V(G) = 4; thêm ca phủ điều kiện. Không dùng CSDL.
    [TestClass]
    public class PasswordHasherTests
    {
        private const string Salt = "AAAAAAAAAAAAAAAAAAAAAA==";   // 16 byte
        private const string HashPart = "AAAAAAAAAAAAAAAAAAAAAA=="; // đúng base64

        public TestContext TestContext { get; set; }

        private void Check(string testCase, bool expected, string password, string stored)
        {
            try
            {
                var actual = PasswordHasher.Verify(password, stored);
                TestContext.WriteLine("ACTUAL|{0}|{1}", testCase, actual ? "true" : "false");
                Assert.AreEqual(expected, actual);
            }
            catch (Exception ex) when (!(ex is AssertFailedException))
            {
                TestContext.WriteLine("ACTUAL|{0}|Ném {1}", testCase, ex.GetType().Name);
                throw;
            }
        }

        [TestMethod]
        public void TC11_MatKhauRong()
        {
            Check("TC11", false, "", PasswordHasher.Hash("123456"));
        }

        [TestMethod]
        public void TC12_ChuoiLuuRong()
        {
            Check("TC12", false, "123456", "");
        }

        [TestMethod]
        public void TC13_SaiSoPhan()
        {
            Check("TC13", false, "123456", "abc");
        }

        [TestMethod]
        public void TC14_SoVongKhongPhaiSo()
        {
            Check("TC14", false, "123456", "abc." + Salt + "." + HashPart);
        }

        [TestMethod]
        public void TC15_SoVongBangKhong()
        {
            Check("TC15", false, "123456", "0." + Salt + "." + HashPart);
        }

        [TestMethod]
        public void TC16_SaiBase64()
        {
            Check("TC16", false, "123456", "10000.###.###");
        }

        [TestMethod]
        public void TC17_DungMatKhau()
        {
            Check("TC17", true, "123456", PasswordHasher.Hash("123456"));
        }

        [TestMethod]
        public void TC18_SaiMatKhau()
        {
            Check("TC18", false, "654321", PasswordHasher.Hash("123456"));
        }

        // TC19, TC20 đang KHÔNG ĐẠT: Verify chỉ bắt FormatException.
        [TestMethod]
        public void TC19_SaltRong()
        {
            Check("TC19", false, "123456", "10000..");
        }

        [TestMethod]
        public void TC20_HashRong()
        {
            Check("TC20", false, "123456", "10000." + Salt + ".");
        }
    }
}
