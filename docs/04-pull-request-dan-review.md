# Fase 4: Pull Request dan Code Review (25 menit)

**Tujuan:** merasakan alur kerja yang dipakai hampir semua tim software: PR, review, perbaikan, merge.

Lakukan alur ini **dua kali**: sekali untuk PR milik Dev A, lalu bertukar peran untuk PR milik Dev B.

## 4.1 Author: buka Pull Request

1. Buka repo di GitHub, klik banner **Compare & pull request** (atau tab **Pull requests, New pull request**).
2. Pastikan: **base: `main`** dan **compare: branch fitur kamu**.
3. **Judul** mengikuti Conventional Commits, misalnya `feat(temperature): add fahrenheit to celsius converter`.
4. Isi deskripsi dari template. Tulis `Closes #1` (sesuai nomor Issue) supaya Issue tertutup otomatis saat PR di-merge.
5. Klik **Create pull request**, lalu beri tahu rekanmu.

## 4.2 Reviewer: review kode

1. Buka PR rekanmu, tab **Files changed**.
2. Beri komentar pada kode:
   - **Single-line:** arahkan kursor ke nomor baris, klik ikon **+**.
   - **Multi-line:** seret ikon **+** dari baris awal ke baris akhir.
3. Wajib memberi **minimal satu komentar konkret**. Contoh komentar yang baik:
   - "Nama parameter `f` kurang jelas, bagaimana kalau `fahrenheit`?"
   - "Belum ada test untuk nilai negatif, bisa ditambahkan?"
   - "Fungsi ini belum punya docstring."
4. Klik **Review changes**, lalu pilih **Request changes** (jika ada yang perlu diperbaiki) atau **Approve**.

### Etika review

- Komentari **kode**, bukan orangnya.
- Berikan alasan, bukan hanya "ganti ini".
- Sebutkan juga satu hal yang sudah bagus.

## 4.3 Author: perbaiki sesuai komentar

Perbaiki **di branch yang sama**, lalu commit dan push. PR otomatis ter-update:

```
git add temperature.py
git commit -m "refactor(temperature): rename parameter for clarity"
git push
```

Balas komentar reviewer di GitHub ("sudah diperbaiki di commit ...").

## 4.4 Reviewer: approve, Author: merge

1. Reviewer memeriksa perbaikan, lalu klik **Approve**.
2. Author klik **Merge pull request**, **Confirm merge**.
3. Klik **Delete branch** (branch fitur sudah tidak diperlukan di GitHub).

## 4.5 Segarkan `main` di laptop (keduanya)

```
git switch main
git pull
git log --oneline --graph
```

Perhatikan bentuk percabangan dan *merge commit* di `git log --graph`. Itu jejak PR yang baru kamu merge.

**Checkpoint fase 4:**

- [ ] 2 PR berstatus **Merged** (satu milik tiap orang)
- [ ] Setiap PR punya minimal satu komentar review dan satu approve
- [ ] Issue #1 dan #2 tertutup otomatis
- [ ] `main` lokal sudah berisi `temperature.py` **dan** `distance.py`

Ada error? Lihat [troubleshooting](troubleshooting.md).
