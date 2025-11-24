import pandas as pd
import numpy as np

df_csv = pd.read_csv("231213_dmg01_01.csv", skiprows=23, usecols=[1,2,3,4,5])
#df2 = pd.read_csv("231213_dmg01_01.csv", skiprows=23, usecols=[1,2,3,4,5]).values

a= df_csv.values * 9800

rows = 210
cols = 6
size = rows * cols
#v = np.array([0]*size).reshape(rows,cols)
v = np.zeros((rows,cols-1))
d = np.zeros((rows,cols-1))


df_csv2 = pd.read_csv("231213_dmg01_01.csv", skiprows=23, usecols=[0,1,2,3,4,5]).values

for i in range(len(df_csv)-1):
    if i < rows :
        for j in range (cols-1):
            v[i+1][j] = (df_csv2[i+1][0] - df_csv2[i][0]) * a[i][j]
            
            #d[i+2][j] = (df_csv2[i+2][0] - df_csv2[i][0]) * v[i+2][j]

            # print(j)
        


if __name__ == '__main__':
    print(df_csv)
    print("-------------------------")
    print(a)
    print(a[0])
    print(a[0][0])
    print("-------------------------")
    print(v)
    print(v[1][0])
    # print(df_csv2)