using System.Linq;
using Microsoft.VisualStudio.TestTools.UnitTesting;
using Student_Management_System.Services;

namespace Student_Management_System.Tests
{
    // SinhVienService.Search, V(G) = 3.
    [TestClass]
    public class SearchTests
    {
        public TestContext TestContext { get; set; }

        [TestInitialize]
        public void Setup()
        {
            TestDatabase.Reset();
        }

        private void Check(string testCase, string keyword, int expected)
        {
            var model = new SinhVienService().Search(keyword);
            TestContext.WriteLine("ACTUAL|{0}|{1} students", testCase, model.SinhViens.Count);

            Assert.AreEqual(expected, model.SinhViens.Count);
            Assert.AreEqual((keyword ?? "").Trim(), model.Keyword);
            CollectionAssert.AreEqual(
                model.SinhViens.Select(x => x.StudentId).OrderBy(x => x).ToList(),
                model.SinhViens.Select(x => x.StudentId).ToList(), "Phải sắp theo mã sinh viên.");
        }

        [TestMethod]
        public void TC32_TuKhoaNull()
        {
            Check("TC32", null, 20);
        }

        [TestMethod]
        public void TC33_TuKhoaToanKhoangTrang()
        {
            Check("TC33", "   ", 20);
        }

        [TestMethod]
        public void TC34_TimTheoMa()
        {
            Check("TC34", "2210005", 1);
        }

        [TestMethod]
        public void TC35_TimTheoKhoaCoKhoangTrang()
        {
            Check("TC35", "  KT  ", 6);
        }
    }

    // DangKyService.Cancel, V(G) = 2.
    [TestClass]
    public class CancelTests
    {
        public TestContext TestContext { get; set; }

        [TestInitialize]
        public void Setup()
        {
            TestDatabase.Reset();
        }

        private ServiceResult Cancel(string testCase, int studentId, int classId)
        {
            var result = new DangKyService().Cancel(studentId, classId);
            TestContext.WriteLine("ACTUAL|{0}|Success = {1}; “{2}”", testCase, result.Success ? "true" : "false", result.Message);
            return result;
        }

        [TestMethod]
        public void TC36_ChuaDangKy()
        {
            var result = Cancel("TC36", 2210001, 106);

            Assert.IsFalse(result.Success);
            Assert.AreEqual("Bạn chưa đăng ký lớp này.", result.Message);
            Assert.AreEqual(2, TestDatabase.Count("DangKyHocPhan WHERE StudentId = 2210001"));
        }

        [TestMethod]
        public void TC37_HuyThanhCong()
        {
            var result = Cancel("TC37", 2210001, 101);

            Assert.IsTrue(result.Success);
            Assert.AreEqual("Đã hủy đăng ký lớp Lập trình C#.", result.Message);
            Assert.AreEqual(0, TestDatabase.Count("DangKyHocPhan WHERE StudentId = 2210001 AND ClassId = 101"));
        }
    }
}
