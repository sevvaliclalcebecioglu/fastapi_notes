# Bir sınıfı da bir değişkenin tipi olarak kullanabiliriz.

class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

# Sonra bir değişkeni Person tipinde olacak şekilde bildirebilirsiniz:

def get_person_name(one_person: Person):
    return one_person.name

# one.person. Ve sonra, yine tüm editör desteğini alırsınız:

# Bunun "one_person, Person sınıfının bir instance'ıdır (nesne/örnek)" anlamına geldiğine dikkat edin.

# "one_person, Person adlı class'tır" anlamına gelmez.



