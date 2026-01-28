def deep_reverse(l):
    # Ana listeyi ters çeviriyoruz
    l.reverse()
    
    for item in l:
        # Eğer içindeki eleman da bir listeyse, onu da kendi içinde ters çevir
        if isinstance(item, list):
            deep_reverse(item)
    return l

# Test
input_list = [[1, 2], [3, 4], [5, 6, 7]]
print(deep_reverse(input_list))
# Çıktı: [[7, 6, 5], [4, 3], [2, 1]]