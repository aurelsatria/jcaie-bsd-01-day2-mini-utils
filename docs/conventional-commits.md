# Panduan Conventional Commits

Pesan commit yang baik **jelas, ringkas, dan menjelaskan maksud perubahan**, untuk rekan setim, reviewer, dan dirimu sendiri di masa depan.

## Format

```
<tipe>(<scope opsional>): <deskripsi singkat>

<body opsional: penjelasan lebih panjang>

<footer opsional: mis. Closes #1>
```

Aturan praktis untuk baris pertama:

- Awali dengan **tipe**, diikuti titik dua dan spasi.
- Pakai huruf kecil, kata kerja bentuk perintah ("add", bukan "added").
- Cukup singkat (idealnya kurang dari 72 karakter), tanpa titik di akhir.
- Satu commit membahas **satu topik**.

## Daftar tipe

| Tipe | Dipakai untuk |
| --- | --- |
| `feat` | Fitur baru |
| `fix` | Perbaikan bug |
| `docs` | Perubahan dokumentasi |
| `test` | Menambah atau mengubah test |
| `refactor` | Perubahan kode yang tidak memperbaiki bug dan tidak menambah fitur (mis. ganti nama variabel) |
| `style` | Perubahan gaya/format kode |
| `perf` | Peningkatan performa |
| `build` | Perubahan build atau dependency |
| `chore` | Perubahan yang tidak terlihat pengguna (mis. `.gitignore`) |

## Contoh buruk dan baik

| Buruk | Baik |
| --- | --- |
| `update` | `docs: correct spelling of CHANGELOG` |
| `fix bugs` | `fix(router): fix payload parameter in post request` |
| `fixed typo in readme` | `docs: fix typo in README` |
| `done` | `feat(user-auth): add OAuth2 login support` |

## Contoh untuk sesi ini

```
chore: initial commit with README, .gitignore, and templates
docs: add project description to README
feat(temperature): add fahrenheit to celsius converter
test(temperature): add basic assertions
refactor(temperature): rename parameter for clarity
docs: list temperature feature in README
```

## Pikirkan sebelum commit

1. Apakah commit ini hanya berisi **satu topik**? Jika ada dua topik, pecah jadi dua commit.
2. Sudahkah kamu cek `git status` dan `git diff --staged`, dan semua perubahan memang disengaja?
3. Bisakah rekanmu memahami maksud perubahan hanya dari baris pertama?

Referensi: <https://www.conventionalcommits.org/en/v1.0.0/>
