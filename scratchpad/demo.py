#.To find the first repeated and non-repeated character in a string in Python

# str="apple"

def first_non_repeated(s):
    for char in s:
        if s.count(char)==1:
            return char
    return None

s="apple"
print("first non repeated character : ",first_non_repeated(s))

def first_repeated(s):
    for char in s:
        if s.count(char) > 1:
            return char
    return None


s="apple"
print("first repeated character :",first_repeated(s))





# l=[3, 7, 1, 2, 8, 4, 5]
# missing number from number series is 6


# def missing_number(num):
#     n=len(num)+1
#     total=n*(n+1)//2
#     return total -sum(num)
#
# print(missing_number([3, 7, 1, 2, 8, 4, 5]))