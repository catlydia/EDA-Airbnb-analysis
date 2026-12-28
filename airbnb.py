import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns



df=pd.read_csv('Airbnb_NYC_2019.csv')
pd.set_option('display.max_columns', None)
print(df.head(5))


print(df.isnull().sum())
#check duplicated
print(df.duplicated().sum())
#copy of df set
df_copy=df.copy()
#drop missing from copy
if 'last_review' in df.columns:
   df_copy.drop(['last_review'],axis=1,inplace=True)
#print(df_copy.head())
#print(df_copy.columns)


if 'reviews_per_month' in df.columns:
   df.fillna({'reviews_per_month':0},inplace=True)
if 'last_review' in df.columns:
   df.fillna({'last_review':'2004-1-9'},inplace=True)
print(df.head(3))







#drop duplicate by column



df.drop_duplicates(subset='id',keep='first',inplace=True)
print(df.head(3))


#rremove outliers

df=df[df['price']<100]
df=df[df['minimum_nights']<365]
print("Updated df-------------------------------------------------------------------------------\n\n")
print(df.head(10))



print(df.isnull().sum())

df["name"]=df["name"].fillna('Not available')
print(df["name"])

df["host_name"]=df["host_name"].fillna('Not available')
print(df["host_name"])

print(df.isnull().sum())

print(df.dtypes)

# df.to_csv('airbnb_cleaned.csv')


df["latitude"]=df["latitude"].round(5)
df["longitude"]=df["longitude"].round(5)

df=df[df["price"]>0]






#
# Task 1
# What are the most popular neighborhoods for Airbnb rentals in New York City?
# Task 2
# How do prices and availability vary by neighborhood?
# Task 3
# How has the Airbnb market in New York City changed over time?
# Task 4
# Are there any significant trends in:
# Number of listings
# Prices
# Occupancy rates
# Task 5
# Are there any patterns or trends in terms of property types rented out on Airbnb in New York City?
# Task 6
# Are certain types of properties more popular?
# Task 7
# Are certain property types more expensive than others?
# Task 8
# How do reviews and ratings vary across neighborhoods and property types?
# Task 9
# Are there any factors that seem to influence the number of reviews or ratings a property receives?
# Task 10
# How does availability affect pricing and booking behavior?
# Task 11
# Which hosts have the highest number of listings?
# Task 12
# Which neighborhood groups generate the highest Airbnb activity?
# Task 13
# What is the distribution of room types across New York City?
# Task 14
# What is the average price of listings in different neighborhood groups?
# Task 15
# Which areas have the highest minimum night requirements?
# Task 16
# How do review counts differ between room types and neighborhoods?
# Task 17
# Which neighborhood has the maximum number of listings?
# Task 18
# What are the correlations between:
# Price
# Availability
# Reviews
# Minimum nights
# Reviews per month
# Task 19
# Detect outliers in:
# Price
# Minimum nights
# Number of reviews
# Task 20
# Visualize trends and patterns using charts and graphs.




# Task 1
# What are the most popular neighborhoods for Airbnb rentals in New York City?


pop_neigh=(df.groupby("neighbourhood").size().sort_values(ascending=False))

print(pop_neigh.head(5))

# visualization

pop_neigh=pop_neigh.head(10)

print(pop_neigh)
plt.figure(figsize=(10,5))
pop_neigh.plot(kind="bar")
plt.title("Top 10 neighbours")
plt.xlabel("neighbour")
plt.ylabel("listing")
plt.xticks(rotation=45)

plt.show()


# Task 2
# How do prices and availability vary by neighborhood?

price_avail=df.groupby("neighbourhood")[["price","availability_365"]].mean()
print(price_avail.sort_values(by='price',ascending=False).head(5))


# visualization


x=price_avail.sort_values(by='price',ascending=False).head(5)
print("----------------------Task 2",x)
plt.figure(figsize=(10,5))
sns.barplot(data=x,x="neighbourhood",y='price')
plt.show()




# Task 3
# How has the Airbnb market in New York City changed over time?

df['last_review']=pd.to_datetime(df['last_review'], errors='coerce', format='mixed')



df["review_yr"]=df['last_review'].dt.year
yr_list=df.groupby("review_yr").size()
print(yr_list)

#visualization

yr_list.plot(marker='o')
plt.show()


#
#
# # Task 4
# # Are there any significant trends in:
# # Number of listings
# # Prices
# # Occupancy rates
#
yr_stat=df.groupby("review_yr").agg({'id':'count','price':'mean','availability_365':'mean'})
print(yr_stat)

#visualization

yr_stat['id'].plot(marker='o')
yr_stat['price'].plot(marker='o')
yr_stat['availability_365'].plot(marker='o')
plt.show()



# Task 5
# Are there any patterns or trends in terms of property types rented out on Airbnb in New York City?

prop_type_count=df["room_type"].value_counts()
print(prop_type_count)

#visualization

plt.figure(figsize=(8,5))
sns.countplot(x='room_type',data=df)
plt.show()
y=df["room_type"].value_counts()
plt.figure(figsize=(8,5))
y.plot(kind="pie",autopct="%1.1f%%")
plt.show()


# Task 6
# Are certain types of properties more popular?

print("Most popular ",prop_type_count.head(1))
# Task 7
# Are certain property types more expensive than others?


room_price=df.groupby('room_type')['price'].mean()
print(room_price.sort_values(ascending=False))

#visualization

sns.barplot(x='room_type',y='price',data=df,estimator=np.mean)
plt.show()


# Task 8
# How do reviews and ratings vary across neighborhoods and property types?

review_rating=df.groupby(['neighbourhood','room_type'])['number_of_reviews'].mean()
print(review_rating)

#visualization

pivot=pd.pivot_table(df,index='neighbourhood_group',columns='room_type',values='number_of_reviews',aggfunc='mean')
print("------------------------------------pivot",pivot)

sns.heatmap(pivot,annot=True)
plt.show()


# Task 9
# Are there any factors that seem to influence the number of reviews or ratings a property receives?


review_corr=df[["number_of_reviews",'price','availability_365','minimum_nights','reviews_per_month']].corr()
print(review_corr)

#visualization

plt.figure(figsize=(15,15))
sns.pairplot(df[["number_of_reviews",'price','availability_365','minimum_nights','reviews_per_month']])
plt.show()
# Task 10
# How does availability affect pricing and booking behavior?


plt.figure(figsize=(8,5))
sns.scatterplot(x='availability_365',y='price',data=df)
plt.show()



plt.figure(figsize=(8,5))
sns.heatmap(review_corr,annot=True,cmap='coolwarm')
plt.show()

df['avail_grp']=pd.cut(df['availability_365'],
bins=[0,90,180,270,365],labels=['Low',"Med","High","V.High"])
avg_price=df.groupby('avail_grp')['price'].mean()
avg_price.plot(kind="bar")
plt.show()



# Task 11
# Which hosts have the highest number of listings?


top_hosting=df.groupby('host_name').size().sort_values(ascending=False).head(5)
print(top_hosting.head(1))


#visualization

top_hosting.plot(kind="bar")
plt.show()

# Task 12
# Which neighborhood groups generate the highest Airbnb activity?

top_activity=df.groupby('neighbourhood_group').size().sort_values(ascending=False)
print(top_activity.head(3))


# Task 13
# What is the distribution of room types across New York City?

rppm_dist=df["room_type"].value_counts()
print(rppm_dist)



# Task 14
# What is the average price of listings in different neighborhood groups?

avg_price_neigh=df.groupby('neighbourhood_group')['price'].mean().sort_values(ascending=False)
print(avg_price_neigh)


# Task 15
# Which areas have the highest minimum night requirements?

min_night=df.groupby('neighbourhood')['minimum_nights'].sum().sort_values(ascending=False)
print(min_night.head(5))

# Task 16
# How do review counts differ between room types and neighborhoods?

review_total=df.groupby(['neighbourhood_group','room_type'])['number_of_reviews'].mean()
print(review_total)

# Task 17
# Which neighborhood has the maximum number of listings?

max_list=df['neighbourhood'].value_counts()
print(max_list.head(1))

# Task 18
# What are the correlations between:
# Price
# Availability
# Reviews
# Minimum nights
# Reviews per month
# Task 19
# Detect outliers in:
# Price
# Minimum nights
# Number of reviews

outlir=['price','minimum_nights','number_of_reviews']
for col in outlir:
   plt.figure(figsize=(8,5))
   sns.boxplot(x=df[col])
   plt.show()


# Task 20
# Visualize trends and patterns using charts and graphs.


min_night=df.groupby('neighbourhood')['minimum_nights'].sum().sort_values(ascending=False)
print(min_night.head(5))


