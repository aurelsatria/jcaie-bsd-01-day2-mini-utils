# Git & GitHub Practice Session

Repo resource untuk **practice session Git & GitHub** (Programming Fundamental, Job Connector Program).

Di sesi ini kamu **tidak sekadar menghafal perintah**. Kamu bekerja sebagai developer di tim kecil bersama rekan pasanganmu: mengerjakan ticket, membuat branch, menulis commit yang rapi, membuka Pull Request, saling me-review, dan menyelesaikan merge conflict, persis seperti alur kerja di industri.

## Skenario

Kamu dan pasanganmu adalah dua developer di sebuah startup. Tim kalian membuat library Python kecil bernama **`mini-utils`**. Pengajar berperan sebagai product manager yang sudah menyiapkan daftar ticket. Tugas kalian: kerjakan ticket, review pekerjaan rekan, dan jaga agar branch `main` selalu rapi.

| Peran | Tugas |
| --- | --- |
| **Dev A** | Pemilik repo `mini-utils`: membuat repo, mengundang Dev B, mengerjakan ticket #1 |
| **Dev B** | Collaborator: clone repo, mengerjakan ticket #2 |
| **Author / Reviewer** | Di setiap PR, author dan reviewer adalah orang yang berbeda. Peran bertukar di tiap PR |

## Alur Sesi (120 menit)

| Fase | Menit | Kegiatan | Panduan |
| --- | --- | --- | --- |
| 0 | 15 | Setup Git, akun, dan pairing | [01-setup](docs/01-setup.md) |
| 1 | 15 | Repo lokal, `.gitignore`, 2 commit pertama | [02-repo-lokal-dan-remote](docs/02-repo-lokal-dan-remote.md) |
| 2 | 10 | Push ke GitHub, undang collaborator, clone | [02-repo-lokal-dan-remote](docs/02-repo-lokal-dan-remote.md) |
| 3 | 20 | Issue, feature branch, commit atomic | [03-branch-dan-commit](docs/03-branch-dan-commit.md) |
| 4 | 25 | Pull Request, code review, merge | [04-pull-request-dan-review](docs/04-pull-request-dan-review.md) |
| 5 | 20 | Merge conflict | [05-merge-conflict](docs/05-merge-conflict.md) |
| 6 | 10 | Wrap-up dan pengumpulan | [06-wrap-up](docs/06-wrap-up.md) |

## Isi Repo Ini

```
git-practice-session/
├── README.md                  # kamu sedang membaca ini
├── docs/
│   ├── 01-setup.md            # install Git, konfigurasi, login GitHub
│   ├── 02-repo-lokal-dan-remote.md
│   ├── 03-branch-dan-commit.md
│   ├── 04-pull-request-dan-review.md
│   ├── 05-merge-conflict.md
│   ├── 06-wrap-up.md
│   ├── checklist.md           # centang progresmu per fase
│   ├── cheatsheet.md          # perintah Git yang dipakai
│   ├── conventional-commits.md
│   └── troubleshooting.md     # error umum dan solusinya
├── tickets/                   # daftar ticket (5 ticket)
├── starter/                   # file awal untuk repo mini-utils milikmu
│   ├── README.md
│   ├── .gitignore
│   └── .github/               # template Issue dan Pull Request
└── tools/
    ├── check_setup.py         # cek kesiapan laptop sebelum mulai
    └── verify_repo.py         # cek mandiri repo mini-utils milikmu
```

## Quick Start

1. Ambil repo ini (clone atau download ZIP dari pengajar), lalu di dalam foldernya jalankan:

   ```
   python tools/check_setup.py
   ```

   Perbaiki semua yang bertanda `[FAIL]` dengan panduan [01-setup](docs/01-setup.md).

2. Cari pasanganmu, tentukan siapa Dev A dan Dev B.
3. Ikuti panduan fase demi fase. Setiap fase punya **checkpoint**: jangan lanjut sebelum checkpoint tercapai. Angkat tangan atau tulis di chat jika macet.
4. Saat selesai, jalankan pengecekan mandiri di folder `mini-utils` milikmu:

   ```
   python /path/ke/git-practice-session/tools/verify_repo.py
   ```

## Aturan Main

1. **Jangan commit langsung ke `main`** setelah fase 2. Semua perubahan lewat branch dan Pull Request.
2. Nama branch: `feat/...`, `fix/...`, `docs/...` (huruf kecil, pakai tanda hubung).
3. Pesan commit mengikuti [Conventional Commits](docs/conventional-commits.md).
4. Setiap PR di-review oleh rekan, bukan oleh author sendiri.
5. **Jangan pernah commit** password, API key, atau file `.env`.
6. Boleh bertanya ke AI untuk memahami pesan error. Tetap pahami alasan di balik tiap perintah yang kamu jalankan, jangan sekadar salin-tempel.

## Deliverable

Kirim ke pengajar: **link repo GitHub `mini-utils`** pasanganmu beserta link PR yang sudah ter-merge.

Selamat berlatih!
