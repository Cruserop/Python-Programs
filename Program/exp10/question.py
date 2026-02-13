import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#exp 1 
print("Experiment 1")
arr = np.array([1, 2, 3, 4, 5])
total_sum = np.sum(arr)
print("Sum of elements:", total_sum)


#exp2
print("Experiment 2")
arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
row_sum = np.sum(arr_2d, axis=1)
col_sum = np.sum(arr_2d, axis=0)
second_max = np.sort(arr_2d.flatten())[-2]

print("Row Sum:", row_sum)
print("Column Sum:", col_sum)
print("Second Max Element:", second_max)


#exp3
print("Experiment 3")
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
product = np.dot(A, B)
print("Matrix Multiplication Result:\n", product)



#exp4
print("Experiment 4")
data = {
    'X': [78, 85, 96, 80, 86],
    'Y': [84, 94, 89, 83, 86],
    'Z': [86, 97, 96, 72, 83]
}
df = pd.DataFrame(data)
result = df['X']**(df['Y'])  
powered_df = pd.DataFrame()
powered_df['X'] = df['X'] ** 1  
powered_df['Y'] = df['Y'] ** 1  
powered_df['Z'] = df['Z'] ** 1  
print(powered_df)


#exp5
print("Experiment 5")
exam_data = {
    'name': ['Anastasia', 'Dima', 'Katherine', 'James', 'Emily', 'Michael',
             'Matthew', 'Laura', 'Kevin', 'Jonas'],
    'score': [12.5, 9, 16.5, np.nan, 9, 20, 14.5, np.nan, 8, 19],
    'attempts': [1, 3, 2, 3, 3, 1, 1, 2, 1, 1],
    'qualify': ['yes', 'no', 'yes', 'no', 'no', 'yes', 'yes', 'no', 'no', 'yes']
}
labels = ['a','b','c','d','e','f','g','h','i','j']
df = pd.DataFrame(exam_data, index=labels)
print(df.iloc[:3])


#exp6
print("Experiment 6")
df.fillna(value=0, inplace=True)
print(df)

#exp7
plt.plot([1, 2, 3], [4, 5, 6])
plt.title("Line Plot")
plt.show()


plt.bar(['A', 'B', 'C'], [5, 7, 3])
plt.title("Bar Plot")
plt.show()


plt.pie([10, 20, 30], labels=['A', 'B', 'C'], autopct='%1.1f%%')
plt.title("Pie Chart")
plt.show()

