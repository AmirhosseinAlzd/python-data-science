import pandas as pd
df = pd.read_csv('../datasets/restaurants.csv')
#df.head(n=12)
#df.tail(n=12)
#df.shape
#df.columns
#df.drop(['seat' , 'id'] , axis = 1 , inplace = True)
#print(df['location'])
#print(df.info())
#print(df[df['menu items'].isnull()])
#print(df['chain'].unique())
#print(df['chain'].value_counts())
#df['chain'].fillna(False , inplace = True)

#print(df['chain'].value_counts())

#print(df['chain'].isnull().sum())
#df['chain'].fillna(False , inplace=True)
#print('=============')
#print(df['chain'].isnull().sum())
