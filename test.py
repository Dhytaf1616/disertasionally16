import pandas as pd

df = pd.read_csv("231213_dmg01_01.csv", skiprows=23, usecols=[1,2,3,4,5])
df2 = pd.read_csv("231213_dmg01_01.csv", skiprows=23, usecols=[1,2,3,4,5]).values

if __name__ == '__main__':
    print(df)
    print("-------------------------")
    print(df2)
    print(df2[0])
    print(df2[0][0])