import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('../datasets/restaurants.csv')
#df.drop(['id'] , axis=1 , inplace= True )
#print(df[df['chain'].isnull()])
#print(df['id'].unique())
#print(df['chain'].value_counts())
#df['chain'].fillna(False , inplace = True)
#print(df['chain'].isnull().sum())
#num_types = df['chain'].value_counts()
#num_types.plot(kind= 'bar' , rot = 0)
#num_types.plot.pie(autopct='%1.1f%%', startangle=90)
#chainy = df.groupby(['type' , 'location'])['location'].count().sort_values()
#print(chainy)
#chainy.plot(kind= 'bar' , rot = 0)
#plt.show()
is_chain = df[df['chain'] == True]
print(is_chain)
