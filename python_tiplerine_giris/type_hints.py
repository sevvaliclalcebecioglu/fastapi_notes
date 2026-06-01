# değişkenlerimizin tiplerini belirtmek, editörler ve araçlar açısından bize daha iyi destek sağlayabilir.

def get_full_name(first_name, last_name):
    full_name = first_name.title() + " " + last_name.title()
    return full_name


print(get_full_name("john", "doe"))

# bu programı çalıştırdığımız zaman "John Doe" çıktısını alırız. Ancak, bu fonksiyonun parametrelerinin ve dönüş değerinin tiplerini belirtmediğimiz için, editörler ve araçlar bu konuda bize yardımcı olamazlar.

# yazdığımız fonksiyon şunları yapar:
# 1. first_name ve last_name parametrelerini alır.
# 2. Bu parametrelerin her birini title() metodunu kullanarak baş harflerini büyük yapar.
# 3. İki parametreyi birleştirerek tam adı oluşturur ve döndürür.

# type hinting kullanarak bu fonksiyonu şu şekilde yazabiliriz:

def get_full_name(first_name: str, last_name: str):
    full_name = first_name.title() + " " + last_name.title()
    return full_name


print(get_full_name("john", "doe"))

# bu = ile aynı şey değildir. : ile bir değişkenin tipini belirtirken, = ile bir değişkene değer atarız. Type hinting, kodun okunabilirliğini artırır ve editörlerin bize daha iyi destek sağlamasına yardımcı olur. Ancak, Python'da type hinting zorunlu değildir ve kodun çalışmasını engellemez.

# ama fonksiyonu oluştururken mesela first_name. yazıp ctrl + space yaparsak, editör bize str tipine ait metodları gösterecektir. Bu da kod yazarken bize büyük kolaylık sağlar.

##############################################################################

def get_name_with_age(name: str, age: int):
    name_with_age = name + " is this old: " + age
    return name_with_age

# editör değişken tiplerini bildiği için, sadece completion değil, aynı zamanda bize hataları da gösterebilir. Örneğin, yukarıdaki fonksiyonda age değişkeni int tipinde belirtilmiş, ancak biz age'yi string olarak kullanmaya çalıştık. Bu durumda editör bize bir hata gösterecektir çünkü int ve str tipleri birbirine uymaz.

# artık bunu düzeltmemiz gerekiyor: age i str tipine çevirelim:

def get_name_with_age(name: str, age: int):
    name_with_age = name + " is this old: " + str(age)
    return name_with_age