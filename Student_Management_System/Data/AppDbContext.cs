using System.ComponentModel.DataAnnotations.Schema;
using System.Data.Entity;
using Student_Management_System.Models;

namespace Student_Management_System.Data
{
    // Map vào CSDL có sẵn (Database/01_schema.sql). Không dùng migrations.
    public class AppDbContext : DbContext
    {
        static AppDbContext()
        {
            Database.SetInitializer<AppDbContext>(null);
        }

        public AppDbContext() : base("name=AppDbContext")
        {
        }

        public DbSet<GiangVien> GiangViens { get; set; }
        public DbSet<SinhVien> SinhViens { get; set; }
        public DbSet<LopHocPhan> LopHocPhans { get; set; }
        public DbSet<DangKyHocPhan> DangKyHocPhans { get; set; }
        public DbSet<TaiKhoan> TaiKhoans { get; set; }

        protected override void OnModelCreating(DbModelBuilder modelBuilder)
        {
            var giangVien = modelBuilder.Entity<GiangVien>().ToTable("GiangVien");
            giangVien.HasKey(x => x.GiangVienId);
            giangVien.Property(x => x.GiangVienId).HasDatabaseGeneratedOption(DatabaseGeneratedOption.None);
            giangVien.Property(x => x.TenGV).IsRequired().HasMaxLength(100);
            giangVien.Property(x => x.Email).IsUnicode(false).HasMaxLength(100);
            giangVien.Property(x => x.SoDT).IsUnicode(false).HasMaxLength(15);

            var sinhVien = modelBuilder.Entity<SinhVien>().ToTable("SinhVien");
            sinhVien.HasKey(x => x.StudentId);
            sinhVien.Property(x => x.StudentId).HasDatabaseGeneratedOption(DatabaseGeneratedOption.None);
            sinhVien.Property(x => x.TenSV).IsRequired().HasMaxLength(100);
            sinhVien.Property(x => x.Khoa).HasMaxLength(10);
            sinhVien.Property(x => x.Gender).HasMaxLength(10);
            sinhVien.Property(x => x.SoDT).IsUnicode(false).HasMaxLength(15);
            sinhVien.Property(x => x.Email).IsUnicode(false).HasMaxLength(100);

            var lop = modelBuilder.Entity<LopHocPhan>().ToTable("LopHocPhan");
            lop.HasKey(x => x.ClassId);
            lop.Property(x => x.ClassId).HasDatabaseGeneratedOption(DatabaseGeneratedOption.None);
            lop.Property(x => x.TenMon).IsRequired().HasMaxLength(100);
            lop.Property(x => x.ThoiGianHoc).HasMaxLength(100);
            lop.HasOptional(x => x.GiangVien).WithMany().HasForeignKey(x => x.GiangVienId);

            var dangKy = modelBuilder.Entity<DangKyHocPhan>().ToTable("DangKyHocPhan");
            dangKy.HasKey(x => new { x.StudentId, x.ClassId });
            dangKy.HasRequired(x => x.SinhVien).WithMany().HasForeignKey(x => x.StudentId).WillCascadeOnDelete(true);
            dangKy.HasRequired(x => x.LopHocPhan).WithMany().HasForeignKey(x => x.ClassId).WillCascadeOnDelete(false);

            var taiKhoan = modelBuilder.Entity<TaiKhoan>().ToTable("TaiKhoan");
            taiKhoan.HasKey(x => x.Username);
            taiKhoan.Property(x => x.Username).IsUnicode(false).HasMaxLength(50);
            taiKhoan.Property(x => x.MatKhau).IsRequired().IsUnicode(false).HasMaxLength(255);
            taiKhoan.Property(x => x.VaiTro).IsRequired().IsUnicode(false).HasMaxLength(10);
        }
    }
}
