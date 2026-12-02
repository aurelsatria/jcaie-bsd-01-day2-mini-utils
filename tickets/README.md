# Daftar Ticket

Ticket di sini dikerjakan di repo `mini-utils` milikmu. Salin judul, deskripsi, dan acceptance criteria ke **GitHub Issue** (Dev A membuat Issue-nya di fase 3).

| # | Ticket | File | Level | Siapa |
| --- | --- | --- | --- | --- |
| 1 | [Fahrenheit ke Celsius](01-fahrenheit-to-celsius.md) | `temperature.py` | Wajib | Dev A |
| 2 | [Centimeter ke Kilometer](02-cm-to-km.md) | `distance.py` | Wajib | Dev B |
| 3 | [Cek ganjil/genap](03-odd-even.md) | `number.py` | Bonus | Siapa saja |
| 4 | [Cek palindrome](04-palindrome.md) | `text.py` | Bonus | Siapa saja |
| 5 | [Hapus kemunculan pertama substring](05-remove-first-occurrence.md) | `text.py` | Bonus | Siapa saja |

Catatan: ticket #4 dan #5 sama-sama menyentuh `text.py`. Jika dikerjakan bersamaan oleh dua orang, **kemungkinan conflict**. Anggap itu latihan tambahan.

Fokus sesi ini adalah **alur Git**, bukan kerumitan kode. Fungsinya sengaja sederhana. Jika mau, boleh tulis dengan caramu sendiri asalkan acceptance criteria terpenuhi.

## Pola test sederhana

Tanpa framework, cukup `assert`:

```python
from temperature import fahrenheit_to_celsius

assert fahrenheit_to_celsius(32) == 0
assert fahrenheit_to_celsius(212) == 100
print("Semua test lulus")
```

Jalankan dengan `python test_temperature.py`. Jika ada `AssertionError`, berarti ada yang salah.
