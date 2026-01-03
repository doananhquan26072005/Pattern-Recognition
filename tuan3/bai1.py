import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#cau a
data = pd.read_csv(r"D:\nhan_dang_mau\tuan3\mpg.csv", header=0)

print("data chua clear: ")
print(data.isna().sum())


#co thieu du lieu => clear du lieu
data_clear = data.dropna()

print("data da clear: ")
print(data_clear.isna().sum())

#xu ly su dung trung lap
data_clean = data_clear.drop_duplicates()
#cau b
atribute = ['cylinders', 'horsepower', 'weight']
for i in atribute:
    print("trung binh cua ", i, "la: ", data_clean[i].mean(),'& trung vi la: ', data_clean[i].median())

print("(min, max) cua mpg la: (",data_clean['mpg'].min(),',', data_clean['mpg'].max(),")")

Q1 = data_clean['mpg'].quantile(0.25)
Q3 = data_clean['mpg'].quantile(0.75)
IQR = Q3 - Q1

data_Q1 = data_clean[data_clean['mpg'] < Q1 - 1.5 * IQR ]
data_Q1_Q3 = data_Q1[data_Q1['mpg'] > Q3 + 1.5 * IQR]

print(data_Q1_Q3)

#cau c
data_c = data_clean.groupby(['origin']).mean('mpg')
data_c = data_c['mpg'].sort_values()
print("Khu vuc co xe tieu hao it nhien lieu nhat: ")
print(data_c.head(1))

#cau d
plt.hist(data_clean['weight'], bins = 20)
plt.show()

data_d = data_clean[['model_year', 'horsepower']]

data_d_7 = data_d[(data_d['model_year'] >= 70) & (data_d['model_year'] <= 79)]

data_d_8 = data_d[(data_d['model_year'] >= 80) & (data_d['model_year'] <= 89)]

plt.subplot(1 , 2 , 1)
plt.boxplot(data_d_7['horsepower'])
plt.title("thap nien 70")

plt.subplot(1 , 2 , 2)
plt.boxplot(data_d_8['horsepower'])
plt.title("thap nien 80")
plt.show()

"""
Xe từ thập niên 70 có công suất lơn hơn, xu hướng thập niên 70 là sử dụng các
xe có công suất lơn
"""

atribute = ['cylinders', 'horsepower', 'acceleration', 'model_year']
for i in atribute:
    plt.scatter(data_clean['mpg'] , data_clean[i])

plt.show()