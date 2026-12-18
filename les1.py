# Конспект лекции 1
# Фокин Андрей


# Динамическая типизация
x = 1
print(x, type(x))
x = "text"
print(x, type(x))

l = [False, [], (1,"text"), 1.0, 1]
print(l)
print([type(i) for i in l])

import sys


# интересный пример как он резервирует память
l1 = list([])
print(type(l1))
size = sys.getsizeof(l1)
print(sys.getsizeof(l1))
for i in range(1000):
    l1.append(i)
    if sys.getsizeof(l1) != size:
        size = sys.getsizeof(l1)
        print(f"список длинны {len(l1)}\tзанимает {size} байт")


import array as arr
import numpy as np

lst = [x for x in range(1000)]

l_arr = arr.array("i", lst)
l_np = np.array(lst)

for l in [lst, l_arr, l_np]:
    print(f"{type(l)}\t{sys.getsizeof(l)} байт")
# вывод:
# <class 'list'>  8856 байт
# <class 'array.array'>   4080 байт
# <class 'numpy.ndarray'> 8112 байт
# уже видно что питоновский список самый требовательный



# NumPy - Numerical python

# 1.

a = np.array([1,2,3])
print(type(a), a)

a = np.array([1.0,2,3])
print(type(a), a)

b = np.array([4,5,6])
print(type(b), b)

b[2] = 66.5         # А вот тут обрезалась дробная часть
print(type(b), b)   # Массив остался типа int

a = np.array([1.7,2,3], dtype=int)
print(type(a), a)


a = np.array([range(i, i+3) for i in [2,4,6]])
print(type(a),"\n", a)


# Стандартные генерации
a = np.zeros(10, dtype=int)
print(a)

a = np.zeros((5,6), dtype=int)
print(a)

a = np.ones((3,3)) # По умолчанию float
print(a)

a = np.full((2,3), 4931601, dtype=int)
print(a)

a = np.arange(0,20,2)
print(a)

a = np.linspace(0, 1, 17)
print(a)


# np.random
# равномерное распределение от 0 до 1
a = np.random.random(5)
print(a)

a = np.random.random((5,))
print(a)

a = np.random.random((3,3))
print(a)

# (мат ожид, дисперсия, размер)
a = np.random.normal(0, 0.3, (3,3))
print(a)

# равномерное целочисленное с заданным диапазоном
a = np.random.randint(0, 10, (2,2))
print(a)

# Единичная матрица
a = np.eye(3, dtype=np.complex128)
print(a, "\n", a.dtype)

# Указание зерна генерации
np.random.seed(25)

# указываем размер как именованный параметр,
# тк важен порядок аргументов
x1 = np.random.randint(10, size=3)
x2 = np.random.randint(10, size=(3,2))
x3 = np.random.randint(10, size=(3,2,1))
for x in [x1, x2, x3]:
    print(x.ndim, x.shape, x.size)

a = np.array([1, 2, 3, 4, 5])
print(a)
print(a[0])

print(a[-1], a[-2])

a[0] = 100

print(a)

a = np.array([[1,2],[3,4]])
print(a)

print(a[0,0],a[1,1],a[-1,-1])

# аналогично питоновским вложенным спискам работает
print(a[0][1])

# И работают кортежи
point = (0,-1)
print(a[point])

# а вот так уже возвращает исходный массив
# но строки поменяны местами
point = [-1, 0]
print(a[point])



# Slice [нач = 0: кон = размер массива: шаг = 1]

a = np.arange(1,7)
print(a)

print(a[:3]) # print(a[0:3:1])

print(a[3:])

print(a[1:-1])

print(a[::2])

print(a[1::2])


print(a[::-1])

# Срезы многомерных массивов

a = np.random.randint(10,size=(4,3))
print(a)
print(a.ndim, a.shape, a.size)
print(a[1:3,2::-1])

print(a[:, :1] , a[:, :1].shape)    # Один столбец, но размерность осталась 2 
print(a[:, 0] , a[:, 0].shape)      # Одномерный массив из столбца

z = a[:, -1:]   # Берем последний столбец
print(f"z = \n{z}\nz[1] = \n{z[1]}")     # Возвращает не число а список из одного элемента



a0 = a.reshape(12, 1)
print(a0)

a1 = a.reshape(2, 6, order="F")
print(a)
print(a1)

a = np.array([1,2,3,4])
print(a)


a1 = a.reshape(4,1)
a2 = a.reshape(1,4)
print(a1, a1.shape, a1.ndim)
print(a2, a1.shape, a1.ndim)


a1 = a[np.newaxis, :]
a2 = a[:, np.newaxis]
a3 = a[np.newaxis, :, np.newaxis]

for name, a_i in {"a1":a1,"a2":a2,"a3":a3}.items():
    print(f"{name} = \n{a_i} {a_i.ndim}, {a_i.shape}")

