def cube(x):
    return x*x*x
num = (1,2,3,4,5,6,7,8,9,10)

res = map(cube, num)
print(list(res))