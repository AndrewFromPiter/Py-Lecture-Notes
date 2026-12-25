# Конспект лекции 2
# Фокин Андрей

import numpy as np

x = np.array([1,2,3])
y = np.array([4,5])
z = np.array([6])

print(np.concatenate([x,y,z]))
print(np.concatenate([x,z,z]))

x = np.array([
    [1,2,3],
    [4,5,6]
])
y = np.array([
    [7,8,9],
    [10,11,12]
])

print(np.concatenate([x,y]), "axis=0")
print(np.concatenate([x,y], axis=1), "axis=1")

print(np.vstack([x,y]))
print(np.hstack([x,y]))

print(np.dstack([x,y]))

x = np.array([
    [1,2,3,4,5,6],
    [4,5,6,7,8,9]
])
y = np.array([
    [7,8,9,10,11,12],
    [10,11,12,13,14,15]
])

xy = np.vstack([x,y])
print(xy)

print(np.split(xy, [2,3,6], axis=1))
# аналогично
print(np.hsplit(xy, [2,3,6])) # hsplit is equivalent to split with axis=1

print(np.split(xy, 2))
# аналогично
print(np.vsplit(xy, 2)) # vsplit is equivalent to split with axis=0



x = np.array([
    [1,2,3],
    [4,5,6]
])
y = np.array([
    [7,8,9],
    [10,11,12]
])
xy = np.dstack([x,y])

print(x)
print(y)
print(xy)

print(np.dsplit(xy, [1]))



# Универсальные функции (векторные инструкции)

def func(x):
    out = np.empty(len(x))
    for i, el in enumerate(x):
        out[i] = 1.0 / el
    return out

x = np.arange(1, 10)

import timeit

print(x)
print(func(x))

print(1.0/x)
# аналогично
print(np.divide(1.0, x))

print("Замеры времени выполнения")
print("цикл" ,timeit.timeit(stmt="func(x)", globals=globals()))
print("np 1.0 / x", timeit.timeit(stmt="1.0 / x", globals=globals()))
print("np.divide", timeit.timeit(stmt="np.divide(1.0, x)", globals=globals()))

print(x + 1)
print(np.add(x,1))

print(x - 1)
print(x * 2)
print(x / 2)
print(x // 2)

print(-x)

print(x ** 2)
print(x % 2)

print(x * 2 - 2)

x = np.arange(-5,6)
print(x)
print(np.abs(x))
print(abs(x)) # тоже работает

print(np.exp(x)) # e^x
print(np.exp2(x)) # 2^x
print(np.power(2.3, x)) # 2.3^x

print(np.log(x)) # ln(x)
print(np.log2(x)) # log_2(x)
print(np.log10(x))

x = [0, 1e-4, 1e-3, 1e-2, 1e-1]
print(np.exp(x))

# e^x - 1
print(np.expm1(x))

print(np.log(x))
# log(1 + x)
print(np.log1p(x))


x = np.arange(1, 10)
print(x)

# = x + 1
print(np.add.outer(x,x))

print(np.multiply.outer(x,x))



np.random.seed(1)
s = np.random.random(100)

print(sum(s))
print("py sum", timeit.timeit(stmt="sum(s)", globals=globals()))

print(np.sum(s))
print("np sum", timeit.timeit(stmt="np.sum(s)", globals=globals()))


s = np.random.randint(100, size=100)

print(sum(s))
print("py sum int", timeit.timeit(stmt="sum(s)", globals=globals()))

print(np.sum(s))
print("np sum int", timeit.timeit(stmt="np.sum(s)", globals=globals()))



a = np.array([
    [1,2,3,4,5],
    [6,7,8,9,10]
])
print(np.sum(a))

print(np.sum(a, axis=0))
print(np.sum(a, axis=1))

print(a.sum(0))
print(a.sum(1))


a = [1,2,3,4,5]
print(sum(a))
print(sum(a,5))

s = np.random.random(100)
print(np.min(s))


s = np.array([
    [1,2,3,4,5],
    [6,7,8,9,10]
])
print(np.min(s, axis=0))
print(np.min(s, axis=1))


a = np.array([
    [np.nan,2,3,4,5],
    [6,7,8,9,10]
])

print(np.min(a, axis=0))
print(np.max(a, axis=1))

print(np.nanmin(a, axis=0))
print(np.nanmax(a, axis=1))

a = np.array([
    [np.nan,2,3,4,5],
    [np.nan,7,8,9,10]
])

print(np.nanmin(a, axis=0))
print(np.nanmax(a, axis=1))




Транслирование

a = np.array([0,1,2])
b = np.array([5,5,5])

print(a + b)
print(a + 5)
print(a + a)


a = np.array([
    [0,1,2],
    [3,4,5]
])
b = np.array([0,1,2])

print(a + 5)
print(a + b)

c = np.array([
    [1],
    [2]
])

print(b + c)