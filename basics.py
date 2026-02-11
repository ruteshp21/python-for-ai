'''
If, Else, Elif statements
'''

score = 75

if score >= 75:
    print(f"You have scored {score} : Destinction")
elif score >= 60:
    print(f"You have scored {score} : First Class")
else:
    print(f"You have scored {score} : Pass")

'''
For Loop
'''

print("To print numbers in a range")
for i in range(5):
    print(i)

print("To print numbers in a range with lower and upper values")
for i in range (3, 11):
    print(i)

print("To print numbers in a range with lower and upper values with steps")
for i in range (3, 11, 2):
    print(i)

'''
Lists
'''

empty_list = list() #or empty_list = []

my_list = list(["Q", "R", "P", "V", "T"])
print(my_list)

age = 31
my_mixed_list = [1, "Rutesh", True, age]
print(my_mixed_list) # Without print statement also works

# List operations

merged_list = [*my_list, *my_mixed_list]
print(f"Merged list {merged_list}")
#or 
my_list.extend(my_mixed_list)
print(f"Extend list {my_list}")

#extend() vs append()

my_list.append(my_mixed_list)
print(f"Append list {my_list}")

my_list.sort()
print(f"Sorted list {my_list}")

my_list.reverse() #or my_list.sort(reverse=True)
print(f"Reverse list {my_list}")

fruits_list = ["apple", "banana", "grapes", "eggs", "pineapple"]
print(f"List of fruits : {fruits_list}")

fruits_list.append("papaya")
fruits_list.insert(4, "berries")
fruits_list.remove("eggs")
print(f"Modified list of fruits : {fruits_list}")

fruits_list_len = len(fruits_list)
print(f"Length of Fruit list is {fruits_list_len}") #6

my_fruit = fruits_list.pop()
print(f"My fruit is {my_fruit}") #papaya

my_fruit = fruits_list[2]
print(f"My fruit is {my_fruit}") #grapes

my_fruit = fruits_list[-1]
print(f"My fruit is {my_fruit}") #pineapple

fruit_index = fruits_list.index("apple")
print(f"Index posistion of apple {fruit_index}") # 0

is_present = "banana" in fruits_list
print(f"Is banana present {is_present}")

is_absent = "banana" not in fruits_list
print(f"Is banana absent {is_absent}")

duplicate_fruits_list = fruits_list.copy() # shallow copy  
print(f"Duplicate fruit list {duplicate_fruits_list} shallow copy")

copy_fruits_list = fruits_list # reference copy  
print(f"Duplicate fruit list {copy_fruits_list} reference copy")

print(f"Clearing fruits_list")
fruits_list.clear()
print(f"List of fruits : {fruits_list}")

nums = [1, 2, 2, 3, 2]
print(f"Count of number 2 {nums.count(2)}")  # 3

# slicing list[start:stop:step]

nums = [10, 20, 30, 40, 50]
print(f"Slicing the list {nums}")
print(nums[1:4])   # [20, 30, 40]
print(nums[:3])    # [10, 20, 30]
print(nums[2:])    # [30, 40, 50]
print(nums[::-1])  # reverse copy