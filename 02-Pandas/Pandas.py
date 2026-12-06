from turtledemo.penrose import start

import pandas as pd
print(pd.__version__)
data = ['Bulbasur','lvysaur','Venusaur','Charmander','Charmeleon','Charizard']

series = pd.Series(data)

print(series)
