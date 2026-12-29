import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv('Amazon Sale Report.csv')


#print(df['Status'].value_counts()['Shipped'] / df.shape[0] * 100)   #prints percentage shipped items
#print(df.groupby('Order ID')['Status'].nunique())  # prints distinct status of all ids 
#print(df.groupby('Order ID')['Status'].nunique().loc[lambda x: x > 1]) #prints that how much order id havee different status
#print((df[df['Status']=='Cancelled']['Order ID'].nunique()/df['Order ID'].nunique())*100)# prints percentage after treating same order ids as single 
#print(df['Category'].value_counts())
#print(df[df['Category']=='Set'].shape[0]/df.shape[0]) # filters the set rows and then calc percentage 

#print(df['Amount'].sum()/df['Amount'].count()) # count() counts non null values like isnull.sum() calc null values
#print(df[df['Amount']>df['Amount'].quantile(0.75)+(1.5*(df['Amount'].quantile(0.75)-df['Amount'].quantile(0.25)))].shape[0])# prints the upper boundary of dataset 

#q1=df['Amount'].quantile(.25)   # prints no of entries greater than upper boundary 
#q3=df['Amount'].quantile(.75)
#upper=q3+(1.5*(q3-q1))


#print(df['Fulfilment'].value_counts(normalize=True) * 100) #percentage of all categories at one go by using (normalise==True)
# till here univarate analysis is done 
#print(df.groupby('Fulfilment')['Status'].value_counts()) calc each fulfilment method all status 
#print(df[df['Status']=='Cancelled']['Fulfilment'].value_counts(normalize=True)*100) # prints each fullfilment method cancelled record percentage
#print(df[(df['Status']=='Cancelled')&(df['Fulfilment']=='Amazon')].shape[0]/df[df['Fulfilment']=='Amazon'].shape[0])# print percentage of orders cancelled by amazon
#print(df.groupby('Category')['Amount'].mean())
#print(df.groupby('Category')['Amount'].sum()/df['Amount'].sum()) calc percentage of each category wrt amount 
#print(df.groupby(['Category', 'Size']).size()) # calc each category each size no 
#print((df['Courier Status'].value_counts(normalize=True))*100)
#print(df.groupby(['Courier Status','Status']).size())
#delivered = df[(df['Courier Status'] == 'Delivered') & (df['Status'] == 'Shipped - Delivered to Buyer')].shape[0]

#total = df['Courier Status'].count()

#print(df.groupby('Date')['Order ID'].count()) prints each date total no of orders count 
daily_orders = df.groupby('Date')['Order ID'].count()
#print(daily_orders.idxmax())  # Date with highest orders
#print(daily_orders.max())    # Highest order count
#print(daily_orders.mean())
df['Date'] = pd.to_datetime(df['Date'])
#monthly_sales = (df.groupby(df['Date'].dt.month)['Amount'].sum())

#print(monthly_sales)
#print(monthly_sales.mean())
#print(df.groupby(df['Date'].dt.month)['Order ID'].count())

#print(df.groupby(df['Date'].dt.month)['Amount'].sum())
#print(monthly_sales/no)
#df['ship-state']=df['ship-state'].replace({'rajsthan':'Rajasthan','rajasthan':'Rajasthan','RAJASTHAN':'Rajasthan','Rajshthan':'Rajasthan','Rajsthan':'Rajasthan'})
#print(df['ship-state'].unique())
#print(df.groupby('ship-state')['Order ID'].count().sort_values(ascending=False))# show state vise orders .sort_values(ascending=false) show descending order of states
#print(df.groupby('ship-state')['Amount'].sum().sort_values(ascending=False))
state_percentage = (df.groupby('ship-state')['Amount'].sum() / df['Amount'].sum()) * 100 # calc state wise percentage
#print(state_percentage.sort_values(ascending=False))
#print(df.groupby('ship-state')['Order ID'].nunique().sort_values(ascending=False))# prints unique orders for each statedf.groupby('ship-state')['Amount'].sum()/df.groupby('ship-state')['Order ID'].nunique()
#aov=df.groupby('ship-state')['Amount'].sum()/df.groupby('ship-state')['Order ID'].nunique()
#print(aov.sort_values(ascending=False))


city_orders = df.groupby('ship-city')['Order ID'].nunique().sort_values(ascending=False).head(10)

plt.figure(figsize=(14, 7))
plt.bar(city_orders.index, city_orders.values)

plt.xlabel('City')
plt.ylabel('Number of Orders')
plt.title('Top 10 Cities by Order Count')

plt.xticks(rotation=45, ha='right')
plt.tight_layout()

plt.savefig('city_orders.png', bbox_inches='tight', dpi=300)
plt.show()






































