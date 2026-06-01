# tipleri bildirmek için ana yer: fonksiyon parametreleridir. Bu fastAPI ile kullanırkende en çok kullanacağımız yerdir.

# BASİT TİPLER
# Sadece str değil, tüm standart python tiplerini bildirebiliriz.
# Örneğin, int, float, bool, bytes gibi tipleri de kullanabiliriz.

def get_items(item_a: str, item_b: int, item_c: float, item_d: bool, item_e: bytes):
    return item_a, item_b, item_c, item_d, item_e