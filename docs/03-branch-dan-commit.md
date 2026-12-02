# Fase 3: Ticket, Feature Branch, dan Commit Atomic (20 menit)

**Tujuan:** bekerja dengan **GitHub Flow**. Satu ticket, satu branch, commit yang rapi, lalu push.

## 3.1 Buat Issue (ticket)

Dev A membuka tab **Issues** di GitHub, klik **New issue**, lalu membuat Issue #1 dan #2. Isi dari file di folder [`tickets/`](../tickets/) (judul, deskripsi, dan acceptance criteria). Ini meniru pekerjaan product manager menulis ticket.

| Issue | Ticket | Dikerjakan oleh | Nama branch |
| --- | --- | --- | --- |
| #1 | [Fahrenheit ke Celsius](../tickets/01-fahrenheit-to-celsius.md) | Dev A | `feat/temperature-converter` |
| #2 | [Centimeter ke Kilometer](../tickets/02-cm-to-km.md) | Dev B | `feat/distance-converter` |

Ticket #3, #4, dan #5 adalah **bonus** jika kamu selesai lebih cepat.

## 3.2 Mulai dari `main` yang terbaru

Selalu mulai branch baru dari `main` yang up to date:

```
git switch main
git pull
git switch -c feat/temperature-converter      # Dev B: feat/distance-converter
git branch
```

Tanda `*` pada `git branch` menunjukkan branch aktifmu.

## 3.3 Kerjakan ticket dengan commit yang rapi

Prinsip **Separate your topics**: satu commit = satu topik. Kamu akan membuat **dua commit** terpisah: satu untuk kode, satu untuk test.

**Commit 1: fungsi**

Buat file sesuai ticket (misalnya `temperature.py`), lalu:

```
git add temperature.py
git commit -m "feat(temperature): add fahrenheit to celsius converter"
```

**Commit 2: test**

Buat file test sederhana (contoh ada di dalam file ticket), jalankan, lalu commit:

```
python test_temperature.py
git add test_temperature.py
git commit -m "test(temperature): add basic assertions"
```

Gunakan `git add <nama-file>`, bukan `git add .`, supaya kamu sadar persis apa yang masuk ke commit. Cek dulu dengan `git status`.

Lihat [conventional-commits.md](conventional-commits.md) untuk contoh pesan yang baik.

## 3.4 Push branch ke GitHub

```
git push -u origin feat/temperature-converter
```

`-u` dipakai karena ini push pertama untuk branch baru. Buka GitHub dan lihat branch-mu di dropdown branch.

**Checkpoint fase 3:**

- [ ] Branch fitur milikmu terlihat di GitHub
- [ ] `git log --oneline` menampilkan 2 commit baru (feat dan test) di atas 2 commit awal
- [ ] Pesan commit mengikuti Conventional Commits
- [ ] `main` tidak tersentuh

Ada error? Lihat [troubleshooting](troubleshooting.md).
