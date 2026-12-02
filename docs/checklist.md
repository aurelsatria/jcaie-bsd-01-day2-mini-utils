# Checklist Progres

Salin ke catatanmu atau centang di sini. Jangan lanjut ke fase berikutnya sebelum checkpoint tercapai.

## Fase 0: Setup
- [ ] `git --version` 2.23 atau lebih baru
- [ ] Nama dan email sudah diatur (`git config --list`)
- [ ] Metode login GitHub sudah dipilih
- [ ] `python tools/check_setup.py` tanpa `[FAIL]`
- [ ] Pasangan dan peran (Dev A / Dev B) sudah jelas

## Fase 1: Repo lokal
- [ ] Repo `mini-utils` dibuat dengan `git init`
- [ ] Ada `README.md`, `.gitignore`, dan `.github/`
- [ ] 2 commit dengan pesan Conventional Commits
- [ ] Paham beda `git diff` dan `git diff --staged`

## Fase 2: Remote
- [ ] Repo kosong dibuat di GitHub (tanpa README)
- [ ] `git push -u origin main` berhasil
- [ ] Dev B diundang dan berhasil clone
- [ ] Komitmen: tidak commit langsung ke `main` lagi

## Fase 3: Branch dan commit
- [ ] Issue #1 dan #2 dibuat
- [ ] Branch fitur dibuat dari `main` terbaru
- [ ] 2 commit terpisah (kode dan test)
- [ ] Branch ter-push ke GitHub

## Fase 4: Pull Request
- [ ] PR dibuka dengan judul dan deskripsi sesuai template (`Closes #n`)
- [ ] Memberi minimal satu komentar review yang konkret
- [ ] Menerima review, memperbaiki, dan push perbaikan
- [ ] 2 PR ter-merge, `main` lokal sudah di-pull

## Fase 5: Merge conflict
- [ ] Melihat penanda conflict di README
- [ ] Conflict diselesaikan dengan mempertahankan kedua fitur
- [ ] Penanda conflict sudah dihapus semua
- [ ] PR ter-merge

## Fase 6: Wrap-up
- [ ] `verify_repo.py` dijalankan
- [ ] Retro ditulis
- [ ] Link repo dan PR dikirim ke pengajar
