# perulangan
# arr = ["apel", "jeruk", "kelapa", "pisang"]
# for i in arr:
#  arr = ["apel", 9, True, None, 9.90]
# for i in arr:
#     print("Saya", i)

# perulangan dalam perulangan 
# for i in range(0,3):
#     print('apel', i)
#     for j in range (0,3):
#         print('pisang', j)
#         for h in range (0,3):
#              print('jeruk', h)

# for i in range(0,10):
#     print('hai',i)
#     if i > 5:
#         print('apel', i)

# for i in range(0,10):
#     if i==5:
#         continue
#         print('apel', i)
#         print('pisang')
#     print ('hai',i)

# a = int(input('masukkan angka: '))
# while 1 == 1:
#     print('a')
#     break

# for i in range(0, 5):
#     print('*'*(i+1))

# i = 0
# while i < 5:
#     print('*' * (i + 1))
#     i += 1

i = 5
while i > 0:
    print('*' * i)
    i -= 1

i = 0
while i < 5:
    stars = '*' * (2 * i + 1)
    print(stars.center(9))
    i += 1




