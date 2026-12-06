import pandas as pd
data =[100,102,104]

Series= pd.Series(data, index=["a", "b", "c"])
print(Series.loc["a"])
print(Series.loc["b"])
print(Series.loc["c"])


