# Ticket #1: Konversi Fahrenheit ke Celsius

- **Tipe:** feat
- **Dikerjakan oleh:** Dev A
- **File:** `temperature.py`, `test_temperature.py`
- **Nama branch:** `feat/temperature-converter`

## Deskripsi

Buat fungsi yang menerima suhu dalam Fahrenheit dan mengembalikan suhu dalam Celsius.

## Acceptance criteria

- [ ] Fungsi bernama `fahrenheit_to_celsius`
- [ ] Input: suhu Fahrenheit (angka). Output: suhu Celsius (angka)
- [ ] `32` menghasilkan `0`, dan `212` menghasilkan `100`
- [ ] Ada file test sederhana yang bisa dijalankan dengan `python test_temperature.py`

## Rumus

`celsius = (fahrenheit - 32) * 5 / 9`

## Contoh commit

```
feat(temperature): add fahrenheit to celsius converter
test(temperature): add basic assertions
```

## Contoh test

```python
from temperature import fahrenheit_to_celsius

assert fahrenheit_to_celsius(32) == 0
assert fahrenheit_to_celsius(212) == 100
print("Semua test lulus")
```

## Contoh judul Issue

`feat: konversi Fahrenheit ke Celsius`
