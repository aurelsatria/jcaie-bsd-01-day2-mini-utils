# Ticket #4 (Bonus): Cek Palindrome

- **Tipe:** feat
- **File:** `text.py`, `test_text.py`
- **Nama branch:** `feat/palindrome-check`

## Deskripsi

Buat fungsi yang memeriksa apakah sebuah string adalah palindrome (dibaca dari depan dan belakang sama).

## Acceptance criteria

- [ ] Fungsi bernama `is_palindrome`
- [ ] `is_palindrome("madam")` menghasilkan `True`
- [ ] `is_palindrome("hello")` menghasilkan `False`
- [ ] Ada file test sederhana

## Catatan

Ticket ini dan ticket #5 sama-sama mengubah `text.py`. Jika dikerjakan bersamaan oleh dua orang, kamu mungkin menemui merge conflict. Itu bagus untuk latihan.

## Contoh commit

```
feat(text): add palindrome check
test(text): add palindrome assertions
```

## Contoh test

```python
from text import is_palindrome

assert is_palindrome("madam") is True
assert is_palindrome("hello") is False
print("Semua test lulus")
```
