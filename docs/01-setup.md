# Fase 0: Setup (15 menit)

Tujuan: laptopmu siap untuk Git, GitHub, dan Python.

## 1. Yang harus ada

| Kebutuhan | Cek dengan | Catatan |
| --- | --- | --- |
| Akun GitHub | Buka github.com dan login | Daftar gratis jika belum punya |
| Git (versi 2.23+) | `git --version` | Versi ini punya perintah `git switch` |
| Python 3.8+ | `python --version` (atau `python3 --version`) | Untuk menjalankan test sederhana dan tools di repo ini |
| Terminal | | Windows: gunakan **Git Bash** (ikut terpasang bersama Git). macOS/Linux: Terminal bawaan |
| Code editor | | VS Code direkomendasikan |

## 2. Install Git (jika belum)

- **Windows:** unduh dari <https://git-scm.com/downloads>, install dengan opsi bawaan. Setelah itu buka **Git Bash**.
- **macOS:** jalankan `xcode-select --install` di Terminal (atau `brew install git`).
- **Linux (Debian/Ubuntu):** `sudo apt install git`.

## 3. Konfigurasi identitas (wajib, sekali saja)

Ganti nama dan email dengan milikmu. **Email harus sama dengan email akun GitHub-mu.**

```
git config --global user.name "Nama Kamu"
git config --global user.email "email-github-kamu@example.com"
git config --global init.defaultBranch main
```

Baris terakhir membuat branch awal bernama `main` (bukan `master`). Verifikasi:

```
git config --list
```

## 4. Login ke GitHub dari terminal

Sejak 2021, GitHub **tidak menerima password akun** untuk `git push` lewat HTTPS. Pilih **satu** metode saja, ikuti yang diumumkan pengajar:

### Opsi A: GitHub CLI (paling mudah)

1. Install dari <https://cli.github.com>.
2. Jalankan:

   ```
   gh auth login
   gh auth setup-git
   ```

3. Pilih `GitHub.com`, `HTTPS`, lalu login lewat browser.

### Opsi B: Personal Access Token (PAT)

1. GitHub, klik foto profil, **Settings**, **Developer settings**, **Personal access tokens**.
2. Buat token dengan akses ke repository (scope `repo` untuk classic token), dengan masa berlaku pendek.
3. Saat `git push` meminta password, **tempel token** tersebut, bukan password akunmu.
4. Simpan token di tempat aman. **Jangan** tulis token di file mana pun di repo.

Di Windows, Git for Windows biasanya membuka jendela login browser otomatis (Git Credential Manager), sehingga langkah ini sering tidak perlu.

### Opsi C: SSH key

Ikuti panduan resmi: <https://docs.github.com/en/authentication/connecting-to-github-with-ssh>. Jika memakai SSH, URL remote berbentuk `git@github.com:<username>/mini-utils.git`.

## 5. Ambil repo resource ini

Clone repo ini ke laptopmu (URL diberikan pengajar), atau unduh ZIP-nya lalu ekstrak:

```
git clone <URL-repo-resource>
cd git-practice-session
```

## 6. Jalankan pengecekan

```
python tools/check_setup.py
```

Jika `python` tidak dikenali, coba `python3` atau `py` (Windows).

## Checkpoint fase 0

- [ ] `git --version` menampilkan versi 2.23 atau lebih baru
- [ ] `git config --list` menampilkan nama dan email kamu
- [ ] Sudah memilih metode login (CLI, PAT, atau SSH)
- [ ] `python tools/check_setup.py` tanpa `[FAIL]`
- [ ] Sudah tahu siapa pasanganmu, siapa Dev A dan siapa Dev B

Ada error? Lihat [troubleshooting](troubleshooting.md).
