# Assignment 4 - Lists

nums = [10, 20, 30, 40, 50, 20, 10, 60, 70]
a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7, 8]

# 1 Sum
s = 0
for i in nums:
    s += i
print("1. Sum =", s)

# 2 Average
c = 0
for i in nums:
    c += 1
print("2. Average =", s / c)

# 3 Index of 40
p = 0
for i in nums:
    if i == 40:
        print("3. Index =", p)
        break
    p += 1

# 4 Check 30 Present
f = 0
for i in nums:
    if i == 30:
        f = 1

if f == 1:
    print("4. Present")
else:
    print("4. Not Present")

# 5 Remove 20
new = []
r = 0

for i in nums:
    if i == 20 and r == 0:
        r = 1
    else:
        new.append(i)

print("5.", new)

# 6 Copy List
copy = []

for i in nums:
    copy.append(i)

print("6.", copy)

# 7 Insert 99 at position 2
new = []
k = 0

for i in nums:
    if k == 2:
        new.append(99)

    new.append(i)
    k += 1

print("7.", new)

# 8 Min and Max
small = nums[0]
large = nums[0]

for i in nums:
    if i < small:
        small = i

    if i > large:
        large = i

print("8. Min =", small)
print("Max =", large)

# 9 Reverse
rev = []

for i in nums:
    rev = [i] + rev

print("9.", rev)

# 10 Duplicates
dup = []

for i in nums:

    count = 0

    for j in nums:
        if i == j:
            count += 1

    if count > 1 and i not in dup:
        dup.append(i)

print("10.", dup)

# 11 Even Odd Count
even = 0
odd = 0

for i in nums:
    if i % 2 == 0:
        even += 1
    else:
        odd += 1

print("11. Even =", even)
print("Odd =", odd)

# 12 Common Elements
common = []

for i in a:
    if i in b:
        common.append(i)

print("12.", common)

# 13 Remove Duplicates
unique = []

for i in nums:
    if i not in unique:
        unique.append(i)

print("13.", unique)

# 14 Second Largest
first = nums[0]
second = nums[0]

for i in nums:

    if i > first:
        second = first
        first = i

    elif i > second and i != first:
        second = i

print("14. Second Largest =", second)

# 15 Difference Between Max and Min
print("15. Difference =", large - small)

# 16 Check 12 and 23
x = [5, 12, 23, 45]

a1 = 0
a2 = 0

for i in x:
    if i == 12:
        a1 = 1

    if i == 23:
        a2 = 1

if a1 == 1 and a2 == 1:
    print("16. True")
else:
    print("16. False")

# 17 Unique Elements Only
u = []

for i in nums:

    count = 0

    for j in nums:
        if i == j:
            count += 1

    if count == 1:
        u.append(i)

print("17.", u)

# 18 Frequency Count
print("18.")

done = []

for i in nums:

    if i not in done:

        count = 0

        for j in nums:
            if i == j:
                count += 1

        print(i, "=", count)

        done.append(i)

# 19 Sorting
arr = []

for i in nums:
    arr.append(i)

n = 0

for i in arr:
    n += 1

for i in range(n):

    for j in range(n - 1):

        if arr[j] > arr[j + 1]:

            temp = arr[j]
            arr[j] = arr[j + 1]
            arr[j + 1] = temp

print("19.", arr)

# 20 Merge Without Duplicates
merge = []

for i in a:
    if i not in merge:
        merge.append(i)

for i in b:
    if i not in merge:
        merge.append(i)

print("20.", merge)