import pandas as pd
dataframe = pd.read_csv("IPL.csv")
print(pd.set_option('display.max_columns', 10))

print(dataframe.head(5))

print(list(dataframe.columns))

print(dataframe.head(5).transpose())

print(dataframe.shape)

print(dataframe.info())

print(dataframe[:5])

print(dataframe[-5:])

print(dataframe['PLAYER NAME'][:5])

print(dataframe[['PLAYER NAME', 'COUNTRY']][:5])

print(dataframe.iloc[4:9, 1:4])

print(dataframe.COUNTRY.value_counts())

print(dataframe.COUNTRY.value_counts(normalize = True)*100)

print(pd.crosstab(dataframe['AGE'], dataframe['COUNTRY']))

print(dataframe[['PLAYER NAME', 'SOLD PRICE']].sort_values('SOLD PRICE')[0:5])

dataframe['PREMIUM'] = dataframe['SOLD PRICE'] - dataframe['BASE PRICE']
print(dataframe[['PLAYER NAME', 'BASE PRICE', 'SOLD PRICE', 'PREMIUM']][0:5])

print(dataframe.groupby(['AGE', 'PLAYING ROLE'])['SOLD PRICE'].mean().reset_index())

dataframe.rename(columns = {'PLAYER NAME': 'NAME OF THE PLAYER', 'SOLD PRICE' : 'VALUE OF PLAYER'}, inplace = True)
print(dataframe.head(5))

print(dataframe[dataframe['SIXERS'] > 80][['PLAYER NAME', 'SIXERS']])

dataframe.drop('Sl. NO.', inplace = True, axis = 1)
print(dataframe)

newdataframe = pd.read_csv('AUTO-MPG.csv')
print(newdataframe.head(5))

print(newdataframe.info())

newdataframe['horsepower'] = pd.to_numeric(newdataframe['horsepower'], errors = 'coerce')
print(newdataframe.info())

print(newdataframe[newdataframe.horsepower.isnull()])

newdataframe = newdataframe.dropna(subset = ['horsepower'])

print(newdataframe[newdataframe.horsepower.isnull()])

import matplotlib.pyplot as plt
import seaborn as sn

sold_price_by_age = dataframe.groupby('AGE')['SOLD PRICE'].mean().reset_index()
sn.barplot(x = 'AGE', y = 'SOLD PRICE', data = sold_price_by_age)
plt.show()

plt.hist(dataframe['SOLD PRICE'], bins = 20)
plt.show()

sn.distplot(dataframe['SOLD PRICE']) //distplot will be reomved
plt.show()

sn.boxplot(dataframe['SOLD PRICE'])
plt.show()

plt.boxplot(dataframe['SOLD PRICE'])
plt.show()

ipl_batsman_df = dataframe[dataframe['PLAYING ROLE'] == 'Batsman']
plt.scatter(x = ipl_batsman_df.SIXERS, y = ipl_batsman_df['SOLD PRICE'])
plt.show()

sn.regplot(x = 'SIXERS', y = 'SOLD PRICE', data = ipl_batsman_df)
plt.show()

influential_features = ['SR-B', 'AVE', 'SIXERS', 'SOLD PRICE']
sn.pairplot(dataframe[influential_features], height = 2)
plt.show()

print(dataframe[influential_features].corr())

sn.heatmap(dataframe[influential_features].corr(), annot = True)
plt.show()








