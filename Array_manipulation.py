import numpy as np
arr=np.array([10,20,30])
arr1=np.append(arr,[70,80])
print(arr1)

a1=np.array([40,50,60])
a2=np.array([50,80,90])
a3=np.concatenate((a1,a2))
print(a3)

a4=np.array([20,40,50,60])
print(np.delete(a4,1))

a5=np.array([
    [10,20,30],
    [40,50,60],
    [70,80,90]
])
print(np.delete(a5,1,axis=0))
print(np.delete(a5,0,axis=1))

a7=np.array([10,20,30])
print(np.insert(a7,1,55))

a8=np.array([
    [10,20,30],
    [40,50,60],
    [70,80,90]
])
print(np.insert(a8,2,66,axis=1))

import numpy as np
# Q1 — append()
arr=[10,20,30]
append=np.append(arr,[40,50])
print(append)

# Q2 — concatenate()
a=[10,20,30]
b=[40,50,60]
con=np.concatenate([a,b])
print(con)

# Q3 — delete()
arr1=[10,20,30,40,50]
new_array=np.delete(arr1,2)
print(new_array)

# Q4 — insert()
arr2=[10,30,40,50,30]
inserted_array=np.insert(arr2,1,20)
print(inserted_array)

# 🟡 Level 2 — 2D Delete & Insert
arr3 = np.array([
    [10,20,30],
    [40,50,60],
    [70,80,90]
])
# Q5
# Delete the second row.
deleted_row=np.delete(arr3,1,axis=0)
print(deleted_row)

# Q6
# Delete the second column
del_row=np.delete(arr3,1,axis=1)
print(del_row)

# Q7
# Delete the first row.
del1_row=np.delete(arr3,0,axis=0)
print(del1_row)

# Q8
# Delete the third column.
del3_column=np.delete(arr3,2,axis=1)
print(del3_column)

# 🟠 Level 3 — 2D Insert
arr8 = np.array([
    [10,20],
    [30,40]
])
# Q9
# Insert this as a new row at index 1:
new_arr=np.insert(arr8,1,[50,60],axis=0)
print(new_arr)

# Q10
# Insert this as a new column at index 1:
column_arr=np.insert(arr8,1,[50,60],axis=1)
print(column_arr)

# Split it into 3 equal parts using np.split().
arr9=np.array([10,20,30,40,50,60])
new_arr9=np.split(arr9,3)
print(new_arr9)

# Split it into 4 equal parts.
arr10=np.array([1,2,3,4,5,6,7,8])
new_arr10=np.split(arr10,4)
print(new_arr10)

# 🟣 Level 5 — Stacking
# Q13 — vstack()
a = np.array([1,2,3])
b = np.array([4,5,6])
n_arr=np.vstack([a,b])
print(n_arr)

# Q14 — hstack()
n1_arr=np.hstack([a,b])
print(n1_arr)


# 🔥 Level 6 — Mixed Challenge
# Delete the middle row and then print the result.
arr10 = np.array([
    [10,20,30],
    [40,50,60],
    [70,80,90]
])
arr_1=np.delete(arr10,1,axis=0)
print(arr_1)

# Q16
# Same array.
# Delete the first column
arr_2=np.delete(arr10,0,axis=1)
print(arr_2)

# Use np.concatenate() to join them vertically.
a = np.array([
    [1,2],
    [3,4]
])
b = np.array([
    [5,6],
    [7,8]
])
arr_3=np.concatenate([a,b])
print(arr_3)

# Q18 ⭐
# Same a and b.
# Use np.concatenate() to join them horizontally.

arr_4=np.concatenate([a,b],axis=1)
print(arr_4)

# Delete the middle column and then insert 99 at the new middle column position.
arr = np.array([
    [10,20,30],
    [40,50,60],
    [70,80,90]
])

new_column=np.delete(arr,1,axis=1)
print(new_column)
column_new=np.insert(new_column,1,99,axis=1)
print(column_new)

# Do all three:
# concatenate() them
# vstack() them
# hstack() them
a1 = np.array([10,20,30])
b1 = np.array([40,50,60])
a1_b1=np.concatenate([a1,b1])
v_stack=np.vstack((a1,b1))
h_stack=np.hstack((a1,b1))
print(a1_b1)
print(v_stack)
print(h_stack)

import numpy as np
# 🔥 Round 1 — axis + Delete
import numpy as np

arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
deleted_row=np.delete(arr,1,axis=0)
print(deleted_row)
deleted_column=np.delete(arr,1,axis=1)
print(deleted_column)
deleted_1st_row=np.delete(arr,0,axis=0)
print(deleted_1st_row)
deleted_3rd_column=np.delete(arr,2,axis=1)
print(deleted_3rd_column)
deleted_3rd_row=np.delete(arr,2,axis=0)
print(deleted_3rd_row)

# 🟠 Round 2 — insert()
arr = np.array([10, 20, 30, 40])
inserted_array=np.insert(arr,2,99)
print(inserted_array)
arr2 = np.array([10, 20, 30])
inserted_array2=np.insert(arr2,0,50)
print(inserted_array2)

# 🔥 Q9 — 2D Insert
arr3 = np.array([
    [10, 20],
    [30, 40]
])
inserted_2D_array2=np.insert(arr3,1,[50,60],axis=0)
print(inserted_2D_array2)
# 🔥 Q10 — 2D Column Insert
new_column_inserted=np.insert(arr3,1,[50,60],axis=1)
print(new_column_inserted)

# 🔵 Round 3 — np.split()
arr4 = np.array([10,20,30,40,50,60])
splitted_array=np.split(arr4,3)
print(splitted_array)

arr5 = np.array([1,2,3,4,5,6,7,8])
new_splitted_arr=np.split(arr5,4)
print(new_splitted_arr)