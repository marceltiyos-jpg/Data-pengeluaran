"""
Program utama Recipe Planner (menu interaktif).
Menggunakan modul recipes.py dan shopping.py
"""

import recipes
import shopping

def demo_seed():
    """Tambahkan beberapa resep contoh untuk demo cepat"""
    if recipes.list_recipes():
        return
    recipes.add_recipe("Pancake", 2,
                       [{'name':'Tepung terigu','qty':150,'unit':'g'},
                        {'name':'Susu','qty':200,'unit':'ml'},
                        {'name':'Telur','qty':1,'unit':'butir'}],
                       ["Campur bahan kering","Tambahkan susu & telur","Masak di wajan"])
    recipes.add_recipe("Salad Buah", 4,
                       [{'name':'Apel','qty':2,'unit':'buah'},
                        {'name':'Pisang','qty':3,'unit':'buah'},
                        {'name':'Yoghurt','qty':200,'unit':'ml'}],
                       ["Potong buah","Campur dengan yoghurt"])
                       
def input_add_recipe():
    name = input("Nama resep: ").strip()
    try:
        servings = int(input("Porsi (servings): "))
    except ValueError:
        print("Porsi harus angka.")
        return
    ingredients = []
    print("Masukkan bahan satu per satu (kosongkan nama untuk selesai):")
    while True:
        iname = input(" - Nama bahan: ").strip()
        if not iname:
            break
        try:
            iqty = float(input("   Jumlah (angka): "))
        except ValueError:
            print("   Jumlah harus angka, ulangi bahan ini.")
            continue
        iunit = input("   Satuan (mis. g, ml, buah, sdt, kosongkan jika tidak ada): ").strip()
        ingredients.append({'name':iname,'qty':iqty,'unit':iunit})
    steps = []
    print("Masukkan langkah (kosongkan untuk selesai):")
    while True:
        s = input(f" Langkah {len(steps)+1}: ").strip()
        if not s:
            break
        steps.append(s)
    try:
        recipes.add_recipe(name, servings, ingredients, steps)
        print(f"Resep '{name}' berhasil disimpan.")
    except Exception as e:
        print("Gagal menyimpan resep:", e)

def view_recipes():
    names = recipes.list_recipes()
    if not names:
        print("Belum ada resep tersimpan.")
        return
    print("\nResep tersedia:")
    for i, n in enumerate(names,1):
        print(f"{i}. {n}")

def view_recipe_detail():
    name = input("Masukkan nama resep untuk dilihat: ").strip()
    r = recipes.get_recipe(name)
    if not r:
        print("Resep tidak ditemukan.")
        return
    print(f"\nResep: {name} (porsi: {r['servings']})")
    print("Bahan:")
    for ing in r['ingredients']:
        print(f" - {ing['name']}: {ing['qty']} {ing.get('unit','')}")
    print("Langkah:")
    for i, s in enumerate(r['steps'],1):
        print(f" {i}. {s}")

def scale_and_show():
    name = input("Resep yang di-scale: ").strip()
    try:
        target = int(input("Target porsi: "))
    except ValueError:
        print("Target porsi harus angka.")
        return
    try:
        scaled = recipes.scale_recipe(name, target)
    except Exception as e:
        print("Error:", e)
        return
    print(f"\nResep '{name}' untuk {scaled['servings']} porsi:")
    for ing in scaled['ingredients']:
        print(f" - {ing['name']}: {ing['qty']} {ing.get('unit','')}")

def plan_meals_and_shopping():
    print("Pilih resep untuk dimasukkan ke meal plan (ketik nama kosong untuk selesai):")
    scaled_recs = []
    while True:
        name = input("Nama resep (atau enter untuk selesai): ").strip()
        if not name:
            break
        if recipes.get_recipe(name) is None:
            print("Resep tidak ditemukan, lewati.")
            continue
        try:
            target = int(input("  Porsi untuk resep ini: "))
        except ValueError:
            print("  Porsi harus angka, resep dilewati.")
            continue
        scaled = recipes.scale_recipe(name, target)
        scaled_recs.append(scaled)
        print(f"  '{name}' ({target} porsi) ditambahkan ke meal plan.")
    if not scaled_recs:
        print("Meal plan kosong.")
        return
    shop = shopping.make_shopping_list(scaled_recs)
    print("\n=== Daftar Belanja ===")
    for item in shop['items']:
        print(f" - {item['name']}: {item['qty']} {item.get('unit','')}")
    print("Catatan:", shop['notes'])

def menu():
    demo_seed()
    while True:
        print("\n=== RECIPE & MEAL PLANNER ===")
        print("1. Tambah Resep")
        print("2. Lihat Daftar Resep")
        print("3. Lihat Detail Resep")
        print("4. Scale Resep (ubah porsi)")
        print("5. Rencanakan Meal & Buat Daftar Belanja")
        print("6. Keluar")
        choice = input("Pilih (1-6): ").strip()
        if choice == "1":
            input_add_recipe()
        elif choice == "2":
            view_recipes()
        elif choice == "3":
            view_recipe_detail()
        elif choice == "4":
            scale_and_show()
        elif choice == "5":
            plan_meals_and_shopping()
        elif choice == "6":
            print("Terima kasih! Selamat memasak.")
            break
        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    menu()