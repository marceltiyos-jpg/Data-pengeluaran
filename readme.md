# Recipe & Meal Planner — Dokumentasi Modul

Dokumentasi ini menjelaskan tiga file utama dalam proyek: `main.py`, `recipes.py`, dan `shopping.py`. Tujuan: memberi gambaran, API/fungsi publik, struktur data, contoh penggunaan, serta saran perbaikan supaya Anda cepat bisa memakai dan mengembangkan proyek ini.

## Ringkasan Proyek

Aplikasi kecil untuk:
- Menyimpan resep (in-memory),
- Mengubah porsi resep (scaling),
- Menggabungkan bahan dari beberapa resep menjadi daftar belanja.
- Menyediakan antarmuka CLI sederhana untuk menambah/menampilkan/merencanakan resep.

Struktur:
```
.
├── recipes.py    # Penyimpanan resep + operasi scale
├── shopping.py   # Penggabungan bahan -> daftar belanja
└── main.py       # CLI interaktif (menu)
```

---

## Penjelasan per-file

### 1. recipes.py
Modul ini menangani penyimpanan resep sederhana dan operasi scaling.

Data internal:
- `_recipes` (dict) — penyimpanan in-memory berbentuk:
  {
    'Nama Resep': {
      'servings': int,
      'ingredients': [ {'name': str, 'qty': float, 'unit': str}, ... ],
      'steps': [str, ...]
    },
    ...
  }

Fungsi publik:
- add_recipe(name, servings, ingredients, steps)
  - Menambah atau memperbarui resep.
  - Argumen:
    - name (str)
    - servings (int > 0)
    - ingredients (list of dict): setiap dict minimal {'name', 'qty'}; 'unit' opsional
    - steps (list of str)
  - Validasi: melempar ValueError jika servings <= 0.
  - Menormalisasi: nama bahan `.strip()`, qty di-cast ke float.

- get_recipe(name)
  - Mengembalikan dict resep atau None jika tidak ditemukan.

- list_recipes()
  - Mengembalikan list nama resep yang tersimpan.

- scale_recipe(name, target_servings)
  - Mengembalikan salinan resep dengan bahan yang telah diskalakan ke `target_servings`.
  - Menghitung faktor = target_servings / original_servings.
  - Membulatkan qty hasil hingga 3 desimal.
  - Validasi:
    - KeyError jika resep tidak ditemukan.
    - ValueError jika target_servings <= 0.

Contoh singkat:
```python
import recipes

recipes.add_recipe("Pancake", 2,
                   [{'name':'Tepung terigu','qty':150,'unit':'g'},
                    {'name':'Susu','qty':200,'unit':'ml'}],
                   ["Campur bahan","Masak di wajan"])
scaled = recipes.scale_recipe("Pancake", 4)
# scaled['ingredients'] akan berisi qty yang sudah disesuaikan
```

Catatan:
- Penyimpanan bersifat volatile (in-memory). Tidak ada penyimpanan ke file di modul ini.
- Nama resep di-index persis seperti diberikan (case-sensitive saat lookup).

---

### 2. shopping.py
Modul ini membuat daftar belanja dari beberapa resep (biasanya hasil scaling).

Fungsi publik:
- aggregate_ingredients(list_of_ingredient_lists)
  - Input: list dari list bahan. Contoh: [recipeA['ingredients'], recipeB['ingredients'], ...]
  - Menggabungkan qty berdasarkan pasangan (name, unit). Perbandingan nama dilakukan case-insensitive (`.strip().lower()`), namun item output mempertahankan nama asli pertama yang ditemukan.
  - Mengembalikan list dict: [{'name': str, 'qty': float, 'unit': str}, ...] yang sudah digabungkan dan diurutkan alfabetis berdasarkan nama.

- make_shopping_list(scaled_recipes)
  - Input: list resep yang sudah di-scale (format sama seperti hasil `scale_recipe` di recipes.py).
  - Mengambil `ingredients` dari setiap resep, memanggil `aggregate_ingredients`, dan mengembalikan dict:
    { 'items': [ ... ], 'notes': str }
  - `notes` minimal berisi jumlah resep yang digabungkan.

Contoh singkat:
```python
import shopping

scaled_recipes = [
  {'name': 'Pancake', 'servings': 4, 'ingredients': [{'name':'Telur','qty':2,'unit':'butir'}], 'steps': [...]},
  {'name': 'Omelette', 'servings': 2, 'ingredients': [{'name':'Telur','qty':3,'unit':'butir'}], 'steps': [...]}
]
shop = shopping.make_shopping_list(scaled_recipes)
# shop['items'] akan berisi Telur qty 5 (ditambahkan)
```

Catatan:
- Tidak ada konversi unit (mis. g ↔ kg). Penggabungan hanya terjadi bila unit sama secara string (setelah strip/lower).
- Nama bahan diperlakukan case-insensitive untuk penggabungan, sehingga "Telur" dan "telur" dianggap sama.

---

### 3. main.py
Antarmuka CLI yang menggabungkan `recipes` dan `shopping`. Menu memungkinkan pengguna untuk:
1. Menambah resep secara interaktif
2. Melihat daftar resep
3. Melihat detail resep
4. Mengubah porsi resep (scale)
5. Merencanakan meal & membuat daftar belanja dari beberapa resep
6. Keluar

Alur utama:
- `demo_seed()` menambahkan dua resep contoh (Pancake, Salad Buah) bila `_recipes` kosong — berguna untuk demo.
- Input dari user diambil via `input()`; ada validasi sederhana untuk angka.
- Untuk plan/meals pengguna memilih resep satu per satu, menentukan porsi target, lalu `scale_recipe` dipanggil untuk setiap resep; hasilnya digabungkan menjadi shopping list melalui `shopping.make_shopping_list`.

Menjalankan:
```bash
python main.py
```

Contoh sesi:
- Menambah resep baru: user memasukkan nama resep, porsi, daftar bahan (loop), dan langkah.
- Merencanakan meal: pilih beberapa resep dan target porsi untuk masing-masing → tampilkan daftar belanja teragregasi.

Catatan:
- CLI ini cocok untuk penggunaan lokal/console sederhana. Tidak ada penyimpanan permanen di disk — semua data akan hilang ketika program berakhir (kecuali Anda menambahkan fitur persistensi).

---

## Struktur Data & Kontrak Antar-Modul

- recipes.scale_recipe menghasilkan struktur:
  {
    'name': str,
    'servings': int,
    'ingredients': [ {'name': str, 'qty': float, 'unit': str}, ... ],
    'steps': [str, ...]
  }

- shopping.make_shopping_list menerima list dari dict di atas (atau setidaknya list dict yang memiliki kunci 'ingredients').

- Untuk penggabungan yang andal:
  - Pastikan unit untuk bahan yang sama konsisten (mis. selalu 'g' atau selalu 'kg', bukan campuran).
  - Gunakan penamaan bahan yang konsisten ("Telur" vs "telur") — modul akan menggabungkan case-insensitive, tetapi nama final mengikuti kemunculan pertama.

---

## Validasi & Error Handling

- recipes.add_recipe: ValueError jika servings <= 0.
- recipes.scale_recipe:
  - KeyError jika resep tidak ditemukan.
  - ValueError jika target_servings <= 0.
- main.py melakukan pengecekan input (int/float) namun tetap bisa melempar exception jika kode modul dipanggil dengan input buruk.
- shopping.aggregate_ingredients mengasumsikan setiap item memiliki 'name' dan 'qty'; tidak memvalidasi tipe secara ketat.

---

## Saran Perbaikan & Ekstensi

Beberapa ide untuk meningkatkan proyek:
- Persistensi: simpan resep ke file JSON atau database sehingga data tidak hilang saat program selesai.
- Validasi lebih ketat: cek struktur ingredients saat add_recipe, berikan pesan kesalahan yang lebih ramah.
- Unit conversion: tambahkan kemampuan konversi antar unit umum (g↔kg, ml↔l) saat menggabungkan bahan.
- CLI lebih kuat: gunakan argparse / subcommands atau TUI (text UI) untuk pengalaman pengguna lebih baik.
- Export shopping list: dukungan ke file (CSV/JSON/Plain text) atau cetak rapi.
- Tests: tambahkan unit tests untuk recipes.scale_recipe, shopping.aggregate_ingredients, dan integrasi planner.
- Case-insensitive canonicalization: simpan canonical name untuk bahan (mis. lower + mapping) agar konsistensi lebih baik.

---

## Contoh Penggunaan Programatik (singkat)
```python
# tambah & scale
import recipes, shopping

recipes.add_recipe("Nasi Goreng", 2,
                   [{'name':'Nasi matang','qty':400,'unit':'g'},
                    {'name':'Telur','qty':2,'unit':'butir'}],
                   ["Panaskan minyak","Tumis bumbu","Masak"])
scaled = recipes.scale_recipe("Nasi Goreng", 4)

# buat shopping list dari beberapa resep
shop = shopping.make_shopping_list([scaled])
print(shop['items'])
```

---

## Kesimpulan
- `recipes.py` fokus pada manajemen resep dan scaling bahan.
- `shopping.py` fokus pada agregasi bahan menjadi daftar belanja.
- `main.py` adalah CLI penghubung yang memudahkan interaksi pengguna dengan fungsi-fungsi tersebut.
- Proyek ini ideal sebagai contoh modularisasi kecil dan mudah diperluas (persistensi, validasi, konversi unit, testing).

Jika Anda mau, saya bisa:
- Menambahkan penyimpanan ke file JSON untuk resep,
- Menambahkan unit tests,
- Membuat versi CLI yang menyimpan data ke disk.
Pilih opsi yang Anda inginkan dan saya akan bantu membuatkan perubahan atau file tambahan.