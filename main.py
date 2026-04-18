def top_bolevchilar(n):
    bolevchilar = []
    for i in range(1, n + 1):
        if n % i == 0:
            bolevchilar.append(i)
    return bolevchilar

def top_yigindisi(boleevchilar):
    return sum(boleevchilar)

def tub_emasligini_aniqlash(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def main():
    son = int(input("Son kiriting: "))
    bolevchilar = top_bolevchilar(son)
    yigindisi = top_yigindisi(boleevchilar)
    tub_emas = tub_emasligini_aniqlash(son)
    print("Bo'luvchilar: ", bolevchilar)
    print("Yig'indisi: ", yigindisi)
    if tub_emas:
        print("Son tub")
    else:
        print("Son tub emas")
    b = input("Yana boshqattan sinab ko'rishni xohlaysizmi? (ha/yoq): ")
    if b.lower() == 'ha':
        main()
    else:
        print("Dastur tugadi")

def boshqa_func():
    a = 0
    while a < 10:
        print(a)
        a += 1

class sinf:
    def __init__(self, name, soni):
        self.name = name
        self.soni = soni

    def chiqarish(self):
        print(self.name, self.soni)

def yana_func():
    s = sinf("Sardor", 25)
    s.chiqarish()

def soat():
    import time
    while True:
        print(time.ctime())
        time.sleep(1)

def tugatish_func():
    print("Dastur tugadi")

main()