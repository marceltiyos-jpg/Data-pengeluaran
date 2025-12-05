"""
Modul shopping.py
Membuat daftar belanja dari beberapa resep (yang mungkin sudah di-scale).
Fungsi utama menggabungkan bahan dengan nama sama dan unit sama.
Catatan: unit conversion tidak dilakukan — asumsikan unit konsisten untuk bahan yang sama.
"""

from collections import defaultdict

def aggregate_ingredients(list_of_ingredient_lists):
    """
    Menerima list of ingredient-lists.
    Contoh input: [
        [ {'name':'Telur','qty':2,'unit':'butir'}, ... ],   # resep A
        [ {'name':'Telur','qty':3,'unit':'butir'}, ... ]    # resep B
    ]
    Output: list of dict [{'name','qty','unit'}] dengan penggabungan qty per (name,unit).
    """
    agg = defaultdict(lambda: defaultdict(float))
    for ingr_list in list_of_ingredient_lists:
        for ing in ingr_list:
            key = ing['name'].strip().lower()
            unit = ing.get('unit','').strip().lower()
            agg[(key, unit)]['name'] = ing['name']
            agg[(key, unit)]['unit'] = ing.get('unit','')
            agg[(key, unit)]['qty'] += float(ing['qty'])
    # Bentuk ulang ke list
    result = []
    for (key, unit), info in agg.items():
        result.append({
            'name': info['name'],
            'qty': round(info['qty'],3),
            'unit': info['unit']
        })
    # Urutkan alphabetis untuk konsistensi
    result.sort(key=lambda x: x['name'].lower())
    return result

def make_shopping_list(scaled_recipes):
    """
    scaled_recipes: list of scaled recipe dict seperti hasil scale_recipe
    Mengembalikan dict {'items': [ {'name','qty','unit'}, ... ], 'notes': str}
    """
    lists = [r['ingredients'] for r in scaled_recipes]
    items = aggregate_ingredients(lists)
    notes = f"Total resep: {len(scaled_recipes)}"
    return {'items': items, 'notes': notes}

# Demo singkat
if __name__ == "__main__":
    a = [{'name':'Telur','qty':2,'unit':'butir'},{'name':'Tepung','qty':100,'unit':'g'}]
    b = [{'name':'Telur','qty':3,'unit':'butir'},{'name':'Gula','qty':50,'unit':'g'}]
    print("Shopping list:", make_shopping_list([{'ingredients':a},{'ingredients':b}]))