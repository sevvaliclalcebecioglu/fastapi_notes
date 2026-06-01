# Bazı ek kullanım durumları için standart kütüphanedeki typing modüşünden bazı şeyleri import etmemiz gerekebilir. 
# Örneğin bir şeyin "herhangi bir tür" olduğunu belirtmek istiyorsak, Any tipini kullanabiliriz. Ya da bir fonksiyonun herhangi bir türdeki argümanları kabul ettiğini belirtmek istiyorsak, Callable tipini kullanabiliriz.

from typing import Any


def some_function(data: Any):
    print(data)

