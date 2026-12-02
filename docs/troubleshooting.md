# Troubleshooting

Baca **pesan error-nya sampai habis** dulu. Git biasanya sudah memberi petunjuk. Jika masih buntu, kirim *screenshot* terminalmu ke pengajar.

| Gejala | Penyebab | Solusi |
| --- | --- | --- |
| `Author identity unknown` / `Please tell me who you are` | Belum set nama dan email | `git config --global user.name "..."` dan `git config --global user.email "..."` |
| `fatal: not a git repository` | Terminal tidak berada di folder repo | `cd` ke folder `mini-utils`, cek dengan `pwd` dan `git status` |
| `remote origin already exists` | `git remote add origin` dijalankan dua kali | `git remote -v`, lalu `git remote set-url origin <url-benar>` |
| `repository not found` | Salah ketik username/nama repo, atau belum menerima undangan collaborator | Cek ejaan URL dan cek undangan di email/GitHub |
| Push gagal: `Authentication failed` / diminta password | GitHub tidak menerima password akun untuk HTTPS | Login dengan GitHub CLI (`gh auth login`), atau pakai Personal Access Token sebagai password. Lihat [01-setup](01-setup.md) |
| `Permission denied (publickey)` | SSH key belum terdaftar di GitHub | Ikuti panduan SSH di [01-setup](01-setup.md), atau ganti remote ke HTTPS dengan `git remote set-url origin https://github.com/<user>/mini-utils.git` |
| `failed to push some refs` / `non-fast-forward` / `rejected` | Remote punya commit yang belum ada di lokalmu | `git pull`, selesaikan conflict jika ada, lalu `git push` |
| `The current branch has no upstream branch` | Push pertama untuk branch baru | `git push -u origin <nama-branch>` |
| `nothing to commit, working tree clean` | Tidak ada perubahan, atau sudah ter-commit | `git status` dan `git log --oneline` untuk memeriksa |
| `pathspec '...' did not match any files` | Salah nama file atau salah folder | Cek `ls` dan ejaan nama file |
| `error: pathspec ... did not match` saat `git switch` | Nama branch salah atau belum ada | `git branch -a` untuk melihat daftar branch |
| Terlanjur commit di `main` (belum push) | Lupa pindah branch | `git switch -c feat/nama-fitur` membawa commit ke branch baru. Minta bantuan pengajar untuk mengembalikan `main` |
| File `.env` / `__pycache__` ikut ter-commit | File ditambahkan sebelum masuk `.gitignore` | `git rm --cached <file>`, pastikan ada di `.gitignore`, lalu commit. **Jika `.env` berisi rahasia: anggap bocor dan ganti rahasianya** |
| `CONFLICT (content): Merge conflict in ...` | Dua orang mengubah baris yang sama | Lihat [05-merge-conflict](05-merge-conflict.md) |
| Penanda `<<<<<<<` ikut ter-commit | Lupa menghapus penanda | Hapus penanda di file, lalu `git add` dan `git commit` perbaikan |
| `git commit` membuka layar aneh (Vim) | Commit tanpa `-m` | Tekan `Esc`, ketik `:wq`, lalu Enter. Atau batalkan dengan `Esc`, `:q!`, Enter |
| `git commit -m` error `pathspec` aneh | Tanda hubung hasil salin-tempel berupa en-dash (`–`) | Ketik ulang `-m` secara manual dengan tanda hubung biasa |
| `error: you need to resolve your current index first` | Masih ada conflict yang belum di-`add` | Selesaikan conflict, `git add <file>`, lalu `git commit` |
| Detached HEAD | Checkout ke commit tertentu, bukan branch | `git switch main` (atau branch yang kamu inginkan) |
| `python` tidak dikenali | Python belum terpasang atau nama perintah berbeda | Coba `python3` atau `py`, atau install dari python.org |

## Perintah penyelamat saat bingung

```
git status
git log --oneline --graph --all
git branch -a
git remote -v
```

Empat perintah ini hampir selalu menunjukkan di mana posisimu sekarang.
