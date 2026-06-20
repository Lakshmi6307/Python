# def print_even_numbers():
#     for num in range(1, 21):
#         if num % 2 == 0:
#             print(num)

# if __name__ == "__main__":
#     print_even_numbers()



# print('this is munilakshmi')


# def my_decorator(func):
#     def wrapper():
#         print('befor calling the fumction')

#         func()
#         print("after calling hte fuction")
#     return wrapper

# @my_decorator
# def my_function():
#     print("hello")

# my_function()



# def my_decorator(func):

#     def wrapper(a,b):
#         print("berfore calling the function")

#         func(a,b)
#         print("after calling the function")
#         return func(a,b)
#     return wrapper

# @my_decorator
# def add(a,b):
#     return a+b

# print(add(2,3))





# def my_generator():
#     yield 1
#     yield 2
#     yield 3 

# gen = my_generator()
# print(next(gen))
# print(next(gen))
# print(next(gen))

# def add(a,b):
#     yield a+b

# a=add(10,50)
# print(next(a))

# def sample(name):
#     yield name

# sample1 = sample("munilakshmi")
# print(next(sample1))


# def numbers(n):
#     for i in range(n):
#         yield i

# gen = numbers(5)

# for num in gen:
#     print(num)


# def  fibonacci(n):
#     a,b = 0,1
#     for i in range(n):
#         print(a,end=" ")
#         a,b = b ,a+b

# fibonacci(10)

try:
    a=int(input("enter the number:"))
    b=int(input("enter the number:"))
    c = a/b
except ZeroDivisionError:
    print("cannot divide by zero")
else:
    print("the result is:",c)
finally:
    print("program execution completed")





