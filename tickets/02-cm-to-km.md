# Ticket #2: Konversi Centimeter ke Kilometer

- **Tipe:** feat
- **Dikerjakan oleh:** Dev B
- **File:** `distance.py`, `test_distance.py`
- **Nama branch:** `feat/distance-converter`

## Deskripsi

Buat fungsi yang mengubah jarak dari centimeter ke kilometer dan mengembalikannya sebagai teks berformat `"<angka> km"`.

## Acceptance criteria

- [ ] Fungsi bernama `cm_to_km`
- [ ] `100000` menghasilkan `"1 km"`
- [ ] `150000` menghasilkan `"1.5 km"`
- [ ] Ada file test sederhana yang bisa dijalankan dengan `python test_distance.py`

## Petunjuk

1 km = 100.000 cm. Format `f"{nilai:g} km"` menghapus nol yang tidak perlu (mis. `1.0` menjadi `1`).

## Contoh commit

```
feat(distance): add centimeter to kilometer converter
test(distance): add basic assertions
```

## Contoh test

```python
from distance import cm_to_km

assert cm_to_km(100000) == "1 km"
assert cm_to_km(150000) == "1.5 km"
print("Semua test lulus")
```

## Contoh judul Issue

`feat: konversi centimeter ke kilometer`
