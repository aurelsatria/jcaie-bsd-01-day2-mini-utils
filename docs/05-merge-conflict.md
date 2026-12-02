# Fase 5: Merge Conflict (20 menit)

**Tujuan:** merasakan bahwa conflict itu **normal** di kerja tim dan bisa diselesaikan dengan tenang. Conflict bukan tanda Git rusak, dan pekerjaanmu tidak hilang.

Di fase ini kamu dan pasanganmu **sengaja** mengubah baris yang sama.

## 5.1 Setup (dilakukan bersamaan)

Keduanya mulai dari `main` yang terbaru:

```
git switch main
git pull
git switch -c docs/readme-feature-a        # Dev A
git switch -c docs/readme-feature-b        # Dev B
```

Buka `README.md`. Di bawah `## Fitur` ada baris `- (belum ada)`. **Ganti baris itu**:

- **Dev A** menulis: `- Konversi suhu (Fahrenheit ke Celsius)`
- **Dev B** menulis: `- Konversi jarak (cm ke km)`

Commit dan push branch masing-masing:

```
git add README.md
git commit -m "docs: list temperature feature in README"      # Dev B: "docs: list distance feature in README"
git push -u origin docs/readme-feature-a                      # Dev B: docs/readme-feature-b
```

## 5.2 Merge: siapa cepat dia dapat

1. **Dev A** membuka PR (`docs/readme-feature-a` ke `main`), lalu Dev B me-review dan men-**merge** lebih dulu.
2. **Dev B** membuka PR. GitHub menampilkan peringatan: **"This branch has conflicts that must be resolved"**. Ini yang kita tunggu.

## 5.3 Dev B: selesaikan conflict di laptop

```
git switch docs/readme-feature-b
git fetch origin
git merge origin/main
```

Git menjawab `CONFLICT (content): Merge conflict in README.md`. Jalankan `git status` dan lihat `both modified: README.md`.

Buka `README.md`. Kamu akan melihat penanda seperti ini:

```
<<<<<<< HEAD
- Konversi jarak (cm ke km)
=======
- Konversi suhu (Fahrenheit ke Celsius)
>>>>>>> origin/main
```

| Penanda | Artinya |
| --- | --- |
| `<<<<<<< HEAD` sampai `=======` | Versi dari **branch-mu** |
| `=======` sampai `>>>>>>> origin/main` | Versi dari **main** (milik rekanmu) |

**Menyelesaikan conflict = memutuskan isi akhir.** Di kasus ini, kita ingin **kedua** fitur tertulis. Edit manual hingga hasilnya:

```
- Konversi suhu (Fahrenheit ke Celsius)
- Konversi jarak (cm ke km)
```

**Hapus ketiga baris penanda** (`<<<<<<<`, `=======`, `>>>>>>>`). Lalu simpan dan jalankan:

```
git add README.md
git commit
git push
```

`git commit` tanpa `-m` membuka editor dengan pesan merge bawaan. Terima saja. Jika terminal berubah jadi Vim, tekan `Esc`, ketik `:wq`, lalu Enter.

## 5.4 Selesaikan PR

Segarkan halaman PR Dev B di GitHub. Peringatan conflict sudah hilang. Dev A me-**approve**, Dev B **merge**, lalu keduanya:

```
git switch main
git pull
git log --oneline --graph --all
```

## Catatan: soal rebase

Rebase juga bisa dipakai untuk menggabungkan perubahan, tetapi ia **menulis ulang riwayat commit**. Aturan emasnya: **jangan pernah rebase branch yang sudah dipakai orang lain** (public branch). Di sesi ini kita memakai merge.

**Checkpoint fase 5:**

- [ ] Kamu melihat penanda conflict dengan mata sendiri
- [ ] README di `main` berisi **kedua** fitur
- [ ] Tidak ada penanda `<<<<<<<`, `=======`, atau `>>>>>>>` yang tersisa di file mana pun
- [ ] Kedua PR berstatus **Merged**

Ada error? Lihat [troubleshooting](troubleshooting.md).
