# Fase 1 dan 2: Repo Lokal dan Remote (25 menit)

## Fase 1: Repo lokal dan commit pertama (15 menit), dikerjakan Dev A

**Tujuan:** membuat repo `mini-utils`, memahami alur `edit, diff, add, status, commit`, dan membuat 2 commit pertama.

### 1.1 Buat folder dan inisialisasi repo

Buat foldernya **di samping** folder `git-practice-session` (bukan di dalamnya):

```
cd ..
mkdir mini-utils
cd mini-utils
git init
```

Pastikan kamu berada di dalam folder `mini-utils` sebelum `git init`. Cek dengan `pwd`.

### 1.2 Salin file starter

```
cp ../git-practice-session/starter/README.md .
cp ../git-practice-session/starter/.gitignore .
cp -r ../git-practice-session/starter/.github .
```

Folder `.github` tersembunyi (diawali titik). Template Issue dan Pull Request di dalamnya akan otomatis dipakai GitHub nanti.

Buka `README.md`, ganti `<nama>` di bagian **Anggota Tim** dengan nama kamu dan pasanganmu. **Jangan hapus** baris `- (belum ada)` di bagian Fitur, karena akan dipakai di fase 5.

### 1.3 Commit pertama

Jalankan satu per satu dan **baca outputnya** setiap kali:

```
git status
git add .
git status
git commit -m "chore: initial commit with README, .gitignore, and templates"
```

Perhatikan perubahan `git status` sebelum dan sesudah `git add`. Berkas berpindah dari *untracked* ke *staged*.

### 1.4 Commit kedua

Edit `README.md` (misalnya tambahkan kalimat deskripsi proyek), lalu:

```
git diff
git add README.md
git status
git diff --staged
git commit -m "docs: add project description to README"
```

Pertanyaan untuk dipikirkan: kenapa `git diff` menampilkan perubahan sebelum `git add`, tetapi kosong sesudahnya? Apa bedanya dengan `git diff --staged`?

### 1.5 Lihat riwayat

```
git log --oneline
```

**Checkpoint fase 1:** muncul 2 commit dengan pesan berformat `tipe: deskripsi`.

---

## Fase 2: Remote repository dan kolaborasi (10 menit)

### Dev A

1. Di GitHub: klik **New** di tab Repositories.
2. Nama repo: `mini-utils`. Pilih **Public**.
3. **Jangan centang** Add a README file, Add .gitignore, atau Choose a license. Repo harus kosong. Klik **Create repository**.
4. Hubungkan repo lokal dan push:

```
git remote add origin https://github.com/<username-kamu>/mini-utils.git
git remote -v
git push -u origin main
```

`-u` hanya dipakai saat push pertama untuk mengatur upstream. Setelah itu cukup `git push`.

5. Undang Dev B: **Settings, Collaborators, Add people**, lalu masukkan username GitHub Dev B.

### Dev B

1. Terima undangan (cek email atau notifikasi GitHub).
2. Clone repo (di folder yang sama dengan folder resource, bukan di dalam repo lain):

```
git clone https://github.com/<username-dev-a>/mini-utils.git
cd mini-utils
git log --oneline
```

**Checkpoint fase 2:**

- [ ] Repo `mini-utils` terlihat di GitHub dengan 2 commit
- [ ] Dev B berhasil clone dan `git log --oneline` menampilkan 2 commit yang sama
- [ ] Mulai sekarang, **tidak ada lagi commit langsung ke `main`**

Ada error? Lihat [troubleshooting](troubleshooting.md).
