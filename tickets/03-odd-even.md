# Ticket #3 (Bonus): Cek Bilangan Ganjil atau Genap

- **Tipe:** feat
- **File:** `number.py`, `test_number.py`
- **Nama branch:** `feat/odd-even-check`

## Deskripsi

Buat fungsi yang menerima bilangan bulat `n` dan mengembalikan `True` jika `n` ganjil, `False` jika genap.

## Acceptance criteria

- [ ] Fungsi bernama `is_odd`
- [ ] `is_odd(7)` menghasilkan `True`, `is_odd(10)` menghasilkan `False`
- [ ] Bilangan negatif dan nol ditangani dengan benar (`is_odd(-3)` adalah `True`, `is_odd(0)` adalah `False`)
- [ ] Ada file test sederhana

## Contoh commit

```
feat(number): add odd number check
test(number): add basic assertions
```

## Contoh test

```python
from number import is_odd

assert is_odd(7) is True
assert is_odd(10) is False
assert is_odd(-3) is True
assert is_odd(0) is False
print("Semua test lulus")
```
