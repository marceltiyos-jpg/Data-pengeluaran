"""
Modul recipes.py
Menangani penyimpanan resep sederhana dan operasi scaling (mengubah porsi).
Data disimpan di memori sebagai dict:
{ 'Nama Resep': { 'servings': int, 'ingredients': [ {'name':str,'qty':float,'unit':str}, ... ], 'steps': [str,...] } }
"""

_recipes = {}

def add_recipe(name, servings, ingredients, steps):
    """
    Tambah atau update resep.
    - name (str)
    - servings (int)
    - ingredients (list of dict) setiap dict: {'name','qty','unit'}
    - steps (list of str)
    """
    if servings <= 0:
        raise ValueError("Servings harus > 0")
    _recipes[name] = {
        'servings': int(servings),
        'ingredients': [
            {'name': ing['name'].strip(), 'qty': float(ing['qty']), 'unit': ing.get('unit','')}
            for ing in ingredients
        ],
        'steps': list(steps)
    }

def get_recipe(name):
    """Kembalikan resep (dict) atau None jika tidak ada."""
    return _recipes.get(name)

def list_recipes():
    """Kembalikan list nama resep yang ada."""
    return list(_recipes.keys())

def scale_recipe(name, target_servings):
    """
    Skalakan bahan resep ke jumlah porsi target.
    Mengembalikan dict {'name', 'servings', 'ingredients', 'steps'} dengan qty yang sudah disesuaikan.
    """
    recipe = get_recipe(name)
    if recipe is None:
        raise KeyError(f"Resep '{name}' tidak ditemukan.")
    if target_servings <= 0:
        raise ValueError("target_servings harus > 0")
    factor = target_servings / recipe['servings']
    scaled_ingredients = []
    for ing in recipe['ingredients']:
        scaled_ingredients.append({
            'name': ing['name'],
            'qty': round(ing['qty'] * factor, 3),
            'unit': ing['unit']
        })
    return {
        'name': name,
        'servings': int(target_servings),
        'ingredients': scaled_ingredients,
        'steps': recipe['steps']
    }

# Demo singkat bila dijalankan langsung
if __name__ == "__main__":
    add_recipe("Nasi Goreng", 2,
               [{'name':'Nasi matang','qty':400,'unit':'g'},
                {'name':'Telur','qty':2,'unit':'butir'},
                {'name':'Kecap','qty':2,'unit':'sdt'}],
               ["Panaskan minyak","Tumis bumbu","Masukkan nasi dan telur","Tambahkan kecap"])
    print("Resep tersimpan:", list_recipes())
    print("Scaled (4 porsi):", scale_recipe("Nasi Goreng", 4))