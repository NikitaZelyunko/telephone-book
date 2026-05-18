import math

print("Hello world")

a = 1
b = "2"
c = 1.0
d = False
e = None
print("TYPES:")
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
b = a
a = a + 1
print("b = a; a = a+1")
print(a)
print(b)
b = a
a.__add__(1)  # тоже возвращает новое число

print("__add__")
print(a.__add__(1))
print(a)
print(b)
print("//")
print(5 // 6)
print(6 // 6)
print(7 // 6)
print(13 // 6)
print(-13 // 2)
print("%")
print(5 % 6)
print(6 % 6)
print(7 % 6)
print(14 % 6)
print(-13 % 3)
print(13 % -3)
print(-13 % -3)
print("**")
print(1**1)
print(1**0)
print(2**1)
print(2**0)
print(9**0)
print(2**2)
print(2**8)
print(3**5)
print(9**0.5)
a = 0.56
print("float point")
print(type(a))
print(a * 10)
print(a * 10 == 5.6)
print(type(0.5 * 10))
print(0.5 * 10 == 5)
print(1 / 3)
print(((5 / 6) * 6) == 5)
print(0.56 == 0.56)
print(0.56 * 10 == 0.56 * 10)
print((0.56 * 10) / 10 == 0.56)
print(0.1 + 0.1 == 0.2)
print(0.1 + 0.1 + 0.1 == 0.3)
print(0.1 + 0.1 + 0.1)

print("math lib")
print(math.ceil(4.001))
print(round(4.001))  # round округление к ближайшему целому (нет в math насколько понял)
print(round(4.001, 3))
print(int(4.001))
print(int(4.999))
print(int(-4.001))
print(int(-4.999))
print(0.1 + 0.1)

print("strings")
print("abc abc".split(" "))
print("abc abc".replace("abc", "ABC"))
print(
    "abc"[0], "abc"[1], "abc"[2], "abc"[-1], "abc"[-2], "abc"[-3], "abc"[len("abc") - 1]
)
print("abcdef"[2:4], "abcdef"[2:], "abcdef"[:3], "abcdef"[:6])
new_str = "000000111111"
print(new_str[len(new_str) // 2 :] + new_str[: len(new_str) // 2])

print("abcd".find("b"))
print("abcd".find("ad"))

alphabet = "abcdefgh"
print(f"This is alphabet: {alphabet}")

a = None
b = None


def func1(a: int, b: int) -> int:
    return a + b


print(func1("a", "c"))
