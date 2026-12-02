# Fase 6: Wrap-up dan Pengumpulan (10 menit)

## 1. Baca ceritamu

```
git log --oneline --graph --all
```

Coba "bacakan" cerita tim kalian dari riwayat ini: siapa mengerjakan apa, kapan percabangan terjadi, kapan digabung kembali. Inilah alasan commit message yang rapi itu penting.

## 2. Jalankan pengecekan mandiri

Di dalam folder `mini-utils` milikmu:

```
python ../git-practice-session/tools/verify_repo.py
```

Perbaiki yang bertanda `[FAIL]`. Item `[WARN]` adalah saran perbaikan. Hasil ini hanya alat bantu mandiri. Penilaian akhir dilakukan pengajar.

## 3. Retro (tulis singkat di chat)

1. Bagian mana yang paling membingungkan?
2. Apa yang akan kamu lakukan berbeda di project berikutnya?
3. Satu perintah Git yang sekarang kamu pahami?

## 4. Kumpulkan

Kirim ke pengajar:

- Link repo GitHub `mini-utils`
- Link PR yang sudah ter-merge

## 5. Dua pesan penutup

- **Privasi:** jangan pernah memasukkan API key, password, atau data pelanggan ke repo maupun ke tools AI gratis. Itulah gunanya `.env` ada di `.gitignore`.
- **AI itu seperti kalkulator:** mempercepat, tetapi jika kamu tidak paham "kenapa"-nya, kamu akan kesulitan saat masalah menjadi lebih sulit daripada yang biasa dijawab AI.

## 6. Latihan lanjutan (opsional)

- Kerjakan ticket bonus #3, #4, #5 lewat siklus lengkap: branch, commit, PR, review, merge.
- Coba `git stash`, `git revert`, dan `git log --graph`.
- Eksperimen rebase **hanya di branch lokal milikmu sendiri** yang belum pernah di-push.
- Baca [GitHub Git Cheat Sheet](https://education.github.com/git-cheat-sheet-education.pdf).
