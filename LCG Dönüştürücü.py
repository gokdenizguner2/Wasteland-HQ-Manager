kasa_1 = {"hurda_metal": 50, "kablo": 12, "devre_karti": 3, "bant": 5}
kasa_2 = {"kablo": 8, "pil": 5, "nukleer_cekirdek": 1, "bant": 2}
karaborsa_fiyatlari = {"hurda_metal": 2, "kablo": 5,
                       "devre_karti": 50, "pil": 20, "nukleer_cekirdek": 500, "bant": 3}
toplam_envanter = {}
for item, quantity in kasa_1.items():
    if item in kasa_2:
        total_quantity = quantity + kasa_2[item]
    else:
        total_quantity = quantity
    toplam_envanter[item] = total_quantity
for item, quantity in kasa_2.items():
    if item not in kasa_1:
        total_quantity = quantity
        toplam_envanter[item] = total_quantity
set_1 = set(kasa_1.keys())
set_2 = set(kasa_2.keys())
urunler_a = set_1 - set_2
envanter_degeri = {
    item: toplam_envanter[item] * karaborsa_fiyatlari[item] for item in toplam_envanter}
sorted_envanter = sorted(envanter_degeri.items(),
                         key=lambda x: x[1], reverse=True)
