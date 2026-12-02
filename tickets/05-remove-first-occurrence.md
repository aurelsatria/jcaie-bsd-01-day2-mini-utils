# Ticket #5 (Bonus): Hapus Kemunculan Pertama Substring

- **Tipe:** feat
- **File:** `text.py`, `test_text.py`
- **Nama branch:** `feat/remove-first-occurrence`

## Deskripsi

Buat fungsi yang menghapus **kemunculan pertama** sebuah "search string" dari sebuah string.

## Acceptance criteria

- [ ] Fungsi bernama `remove_first(text, search)`
- [ ] `remove_first("Hello world", "ell")` menghasilkan `"Ho world"`
- [ ] Jika `search` tidak ditemukan, teks dikembalikan apa adanya
- [ ] Hanya kemunculan **pertama** yang dihapus (`remove_first("banana", "an")` menghasilkan `"bana"`)
- [ ] Ada file test sederhana

## Petunjuk

Metode string `replace` punya parameter ketiga untuk membatasi jumlah penggantian.

## Contoh commit

```
feat(text): add remove first occurrence helper
test(text): add remove_first assertions
```

## Contoh test

```python
from text import remove_first

assert remove_first("Hello world", "ell") == "Ho world"
assert remove_first("banana", "an") == "bana"
assert remove_first("abc", "x") == "abc"
print("Semua test lulus")
```
