# string_sample1 = "Hello world world"
#                  #0123456789.......
#                  #   -7-6-5-4-3-2-1
# string_sample2 = "fiRsT LettEr Is LOWErCASE"
# string_sample3 = " **  ! extra whitespace string  ** !   "
# string_sample4 = "DER fluß"

# print(string_sample2.upper())
# print(string_sample4.lower())
# print(string_sample4.casefold())

# print(string_sample2.title())
# print(string_sample2.capitalize())


# print(string_sample3.strip(" *!"))
# print(string_sample3.lstrip(" *!"))
# print(string_sample3.rstrip(" *!"))

# print(string_sample1.replace("world", "planet", 1))
# print(string_sample1.replace(" ", ""))

# print(string_sample1.find("world", 7, 15))
# print(string_sample1.count("world", 7))


# print(string_sample1.replace("world", "planet").upper())

# # [START:END:STEP]
# # print(len(string_sample1))
# # print(string_sample1[0])
# # print(string_sample1[-1])
# # print(string_sample1[6:11])
# # print(string_sample1[-10:-1])
# # print(string_sample1[6:])
# # print(string_sample1[:5])
# # print(string_sample1[::-1])

# # print(id(string_sample1))
# # string_sample1 = string_sample1[:5]
# # print(id(string_sample1))


a = "Hello"
b = "World"

# print(a + " " + b + str(123))

# print(a, b, 123, True, sep="\n", end="")
# print(a)

# name = "Jack"
# salary = 2000

# emp_str = "Hello {0}. Your salary is {1}$. {0}"
# print(emp_str.format(name, salary))

product = "coputer"
price = 1000

text = "This {product} costs {price:.2f}$."
print(text.format(product=product, price=price))

# x = 12231.3456789
# y = 131.1314

# print("The value of x is %.4f" % x)
# print("The value of y is %.2f" % y)

# emp_name = "John"
# emp_age = 30
# emp_salary = 1500

# emp_string = (
#     "Hi, my name is %(name)s! "
#     "I am %(age)s old. "
#     "My salary is %(salary).2f"
#     % {"name": emp_name, "age": emp_age, "salary": emp_salary}
# )
# print(emp_string)



# byte_string = b"\xcf\x84o\xcf\x81\xce\xbdo\xcf\x82"
# print(byte_string)

# # Convert bytes to string using encoding
# print(byte_string.decode("utf-16"))

# raw_str = r"C:\User\User\Data"
# print(raw_str)

# name = "jack"
# salary = 1000
# tax = 1.24

# print(f"This is {name.title()}. His salary is {salary * tax:.2f}$.")

# x = -10

# if x > 0:
#     print("X is greater than 0")
# elif x < 0:
#     print("X is less than 0")
# else:
#     print("X is 0")

# print("Good bye")


# x = 100

# if x > 0:
#     print("1")
# if x > 10:
#     print("2")
# if x > 50:
#     print("3")
# if x == 100:
#     print("4")


idcode = "38803160272"

if len(idcode) == 11:
    print("OK")
else:
    if len(idcode) > 11:
        print("Too long")
    else:
        print("Too short")