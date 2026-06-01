# Bazı tipler köşeli parantez içinde "type parameters" alarak iç tiplerini tanımlayabilir, örneğin "string listesi" list[str] olarak bildirilir.

# Bu şekilde type parameter alabilen tiplere generic types veya generics denir.

# LİST

# Örneğin, str'lerden oluşan bir list olan bir değişken tanımlayalım.
# Değişkeni, aynı iki nokta (:) sözdizimiyle bildirin.
# Tip olarak list yazın
# list, bazı iç tipleri barındıran bir tip olduğundan, bunları köşeli parantez içine yazarsınız:

def process_items(items: list[str]):
    for item in items:
        print(item)


# Köşeli parantez içindeki bu iç tiplere "type parameters" denir.

# Bu durumda str, list'e verilen type parameter'dır.

# Bu şu demektir. "items değişkeni bir list ve bu listedeki her bir öğe str"

# Bunu yaparak, editörünüz listeden öğeleri işlerken bile destek sağlayabilir. Tipler olmadan, bunu başarmak neredeyse imkansızdır.

#################################################################

# TUPLE VE SET 

# Tuple ve set gibi diğer koleksiyon türleri de type parameter alabilir:

# Tuple, birden fazla veriyi değiştirilemez (immutable) şekilde saklar.
# Tuple'lar () ile tanımlanır ve içindeki öğeler virgülle ayrılır. Örneğin, (1, "hello", 3.14) bir tuple'dır.

# Set, benzersiz öğelerden oluşan bir koleksiyondur. Set'ler {} ile tanımlanır ve içindeki öğeler virgülle ayrılır. Örneğin, {1, 2, 3} bir set'tir.

def process_items(items_t: tuple[int, int, str], items_s: set[bytes]):
    return items_t, items_s

# Bu fonksiyon, bir tuple ve bir set alır. Tuple'ın içindeki öğeler sırasıyla int, int ve str tipindedir. Set'in içindeki öğeler ise bytes tipindedir.

#################################################################

# DICT

# Dict, anahtar-değer çiftlerini saklayan bir koleksiyondur. Dict'ler {} ile tanımlanır ve içindeki öğeler virgülle ayrılır. Örneğin, {"name": "Alice", "age": 30} bir dict'tir.

def process_items(prices: dict[str, float]):
    for item_name, item_price in prices.items():
        print(item_name)
        print(item_price)

# Bu fonksiyon, bir dict alır. Dict'in anahtarları str tipindedir ve değerleri float tipindedir. Fonksiyon, dict'teki her bir anahtar-değer çiftini yazdırır.

#################################################################

# UNION

# Bazen bir değişkenin birden fazla tipte olabileceğini belirtmek isteyebilirsiniz. Bu durumda, Union tipini kullanabilirsiniz.

# Bunu tanımlamak için, her iki tipi ayırmak üzere | sembolünü kullanabilirsiniz. Örneğin, str | None ifadesi, bir değişkenin str veya None tipinde olabileceğini belirtir.

def process_item(item: int | str):
    print(item)
    
#################################################################

# NONE

# None, Python'da özel bir değerdir ve genellikle "hiçbir şey" veya "değer yok" anlamına gelir.

# Bir değerin str gibi bir tipi olabileceğini ama aynı zamanda None da olabileceğini bildirebilirsiniz.

def say_hi(name: str | None = None):
    if name is not None:
        print(f"Hey {name}!")
    else:
        print("Hello World")

# Sadece str yerine str | None kullanmak, aslında değer None olabilecekken her zaman str olduğunu varsaydığınız hataları editörün yakalamanıza yardımcı olur.



