import pandas as pd
data = {
    'name':['alice','bob','charlie','david','eva'],
    'age':[25,30,35,40,28],
    'score':[88,92,95,70,85],
    'city':['delhi','mumbai','delhi','bangalore','mumbai']
}
df = pd.DataFrame(data)
print(df)
