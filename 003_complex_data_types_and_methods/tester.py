# empty = []
# empty = list()

# print(type(empty))
# print(bool(empty))

# filled_list = [123, 12.32, "Hello world!", [1, 2, [10, [100, 200, 300], 20, 30], 3, 4, 5], True, None]

# print(len(filled_list))
# print(filled_list[3][2][1][1])
# print(filled_list[0:1])


courses = ["Art", "Geography", "Chemistry", "Math", "1234", "physics", "programming"]
# courses[0] = "Physics"

# courses.append("Physics")
# courses.insert(1, "Programming")

# courses.extend(["Physics", "Programming"])

# if "Math" in courses:
#     courses.remove("Math")

# deleted = courses.pop(0)

# print(deleted)
# print(courses)

# courses.reverse()
# courses.sort(reverse=False)


# print(sorted(courses))

# print(min(courses))
# print(max(courses))
# print(sum([1, 2, 3, 4, 5, 6]))

# print(courses.count("Math"))
# print(courses.index("Math"))

# courses_str = ", ".join(courses)

# print(courses_str)

# text = "Hello people of planet Earth. How are you?"
# print(text.replace(".", "").replace("?", "").lower().split(" "))

# a = [1, 2, 3]
# b = a.copy()
# a.append(4)
# b.append(5)

# print("A", a)
# print("B", b)

# courses.

courses = ("Art", "Geography", "Chemistry", "Math", "1234", "physics", "programming",)

# empty = ()
# empty = tuple()

# print(type(empty))

# print(id(courses))
# courses = list(courses)
# print(id(courses))
# courses[0] = "Literature"
# courses = tuple(courses)

# # id, name, surname, date_added
# x = [
#     (1, "Jack", "Smith", "2004-12-21"),
#     (2, "Mary", "Gold", "s")
# ]
# print(courses)

courses = {"Art", "Geography", "Chemistry", "Math", "Math", "Math",}

# empty = set()
# print(type(empty))

# courses.add("Physics")
# courses.update({"Physics", "English"})

# courses.remove("Math")
# deleted = courses.pop()
# print(deleted)

# print({1, 2, 3}.union({4, 5}))

set1 = {"Math", "Programming", "Physics", "Geography"}
set2 = {"Math", "English", "Estonian", "Physics"}

# print(set1.difference(set2))
# print(set2.difference(set1))
# print(set1)

# set1.difference_update(set2)
# print(set1)

# print(set1 - set2)
# set1 -= set2
# print(set1)


# print(set1.intersection(set2))
# print(set1 & set2)

# print(set1.symmetric_difference(set2))
# print(set1 ^ set2)

# print({"Art", "Geography"}.issubset(courses))
# print(courses.issuperset({"Art", "Geography"}))


# print("Math" not in courses)


# print(list(range(10, 1000, 100)))

# for num in range(10):
#     if num % 2 == 0:
#         print(num, "Even")
#     else:
#         print(num, "Odd")
    

# print("Good Bye")

# names = ["Jack", "Bob", "Sarah", "Samantha", "Jerry"]
# surnames = ["Smith", "Green", "Gold", "Burns", "Summers"]

# for name in names:
#     print("Hello", name)
# for index in range(len(names)):
#     print(index)
#     print("Hello", names[index], surnames[index])


for num1 in range(10):  # 10 loops
    for num2 in range(10):  # 10 x 10 loops = 100
        for num3 in range(10):  # 10 x 100 loops = 1000
            print(num1, num2, num3)