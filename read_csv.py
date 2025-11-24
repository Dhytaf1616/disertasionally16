
import pandas as pd

df = pd.read_csv("data_csv.csv")
print(df)
#print("----------")
#print(df.columns)
#print("----------")
#print(df.shape)
#print("----------")

#list_cols = [1,2]
#print(list_cols)
print("----------")
#df2 = pd.read_csv("datacsv.csv", usecols=[1,2])
#print(df2)


print(df.columns.values)
print(df.columns.values.tolist())
#print(df.rows.values)
#print(df.rows.values.tolist())

print("---------")
print(df.values)

print("---------")
df_col = df[3:9]
print(df_col)
print("--------")
print(df.values[3:9])

print("--------")
list_df = [1,2,3]
print(df.values[3:9, list_df])
print("-------")
print(df.values[4:9, list_df])

#print(df.values[4:9][1])
#print(df_col[1])