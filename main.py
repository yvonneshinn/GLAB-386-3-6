import pandas as pd
df_cars = pd.read_json('cars.json')

df = df_cars
print("====Get all column names using Column Attribute====")
print(df.columns)
print("====Get a single column name by index position====")
print(df.columns[1])
print("====Get multiple column names by index positions====")
print(df.columns[[0, 3, 4]])
print("===========================")
# pull data from same rows
print(df_cars[df_cars.columns[[0,3,4]]])
print("====select a single column, use square brackets [] with the column name====")
print(df['Car'])

# dynamic column selection by position. same thing as above
# print(df_cars[df_cars.columns[0]])

print("====select a multiple columns, use square brackets [] with the column name====")
print(df_cars[['Car','Model', 'quantity']])
