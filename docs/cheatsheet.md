# Cheat Sheet Git yang Dipakai di Sesi Ini

## Konfigurasi (sekali saja)

| Tujuan | Perintah |
| --- | --- |
| Set nama | `git config --global user.name "Nama Kamu"` |
| Set email | `git config --global user.email "kamu@example.com"` |
| Branch awal bernama main | `git config --global init.defaultBranch main` |
| Lihat semua konfigurasi | `git config --list` |

## Alur harian

| Tujuan | Perintah |
| --- | --- |
| Buat repo baru | `git init` |
| Salin repo dari GitHub | `git clone <url>` |
| Lihat status | `git status` |
| Lihat perubahan belum di-stage | `git diff` |
| Lihat perubahan sudah di-stage | `git diff --staged` |
| Stage satu file | `git add <file>` |
| Stage semua perubahan | `git add .` |
| Commit | `git commit -m "feat: ..."` |
| Riwayat ringkas | `git log --oneline` |
| Riwayat bergambar semua branch | `git log --oneline --graph --all` |

## Branch

| Tujuan | Perintah |
| --- | --- |
| Lihat branch | `git branch` |
| Buat dan pindah ke branch baru | `git switch -c <nama-branch>` |
| Pindah ke branch | `git switch <nama-branch>` |
| Gabungkan branch lain ke branch aktif | `git merge <branch>` |
| Hapus branch lokal (sudah ter-merge) | `git branch -d <nama-branch>` |

## Remote

| Tujuan | Perintah |
| --- | --- |
| Hubungkan remote | `git remote add origin <url>` |
| Lihat remote | `git remote -v` |
| Push pertama kali (set upstream) | `git push -u origin <branch>` |
| Push berikutnya | `git push` |
| Ambil perubahan remote tanpa menggabungkan | `git fetch origin` |
| Ambil dan gabungkan dari remote | `git pull` |

## Alur satu ticket (GitHub Flow)

```
git switch main
git pull
git switch -c feat/nama-fitur
# ... edit, lalu:
git add <file>
git commit -m "feat(scope): deskripsi singkat"
git push -u origin feat/nama-fitur
# buka Pull Request di GitHub, review, merge
git switch main
git pull
```

## Menyelamatkan diri

| Situasi | Perintah |
| --- | --- |
| Batalkan stage satu file | `git restore --staged <file>` |
| Buang perubahan di file (belum di-commit) | `git restore <file>` (hati-hati: tidak bisa dibatalkan) |
| Simpan perubahan sementara | `git stash`, lalu `git stash pop` |
| Terlanjur commit di `main` (belum push) | `git switch -c feat/nama-fitur` (commit ikut terbawa), lalu minta bantuan pengajar |
| Ubah pesan commit terakhir (belum push) | `git commit --amend -m "pesan baru"` |

Referensi resmi: <https://git-scm.com/docs> dan [GitHub Git Cheat Sheet](https://education.github.com/git-cheat-sheet-education.pdf).
