import pandas as pd
import numpy as np
pd.set_option('display.max_columns', None)
df=pd.read_csv(r"C:\Users\MECHREVO\Desktop\Excel\messy_ecommerce_data.csv")
# print(df.head())
# print(df.info())
# print(df.isnull().sum())

# gender
# print(df["gender"].unique())
df["gender"]=df["gender"].map({"男":"1","女":"0"})
df=df.dropna(subset=["gender"])
# print(df["gender"].unique())

# age
# print(df["age"].unique())
df["age"]=df["age"].replace({"三十":30})
df["age"]=pd.to_numeric(df["age"])
df.loc[(df["age"]>=85)|(df["age"]<=15),"age"]=np.nan
df["age"]=df["age"].fillna(df["age"].median()).astype(int)
# print(df["age"].unique())
# print(df.info())

# city
# print(df["city"].unique())
# print(df[df["city"]=="iPhone 15"])
df=df.drop(df[df["city"]=="iPhone 15"].index)
# print(df["city"].unique())
# print(df.info())

# product_name和category
# print(df["category"],df["product_name"])

# price*quantity==total_amount判断数据是否有问题(理论比较实际)
df["total_amount"]=pd.to_numeric(df["total_amount"])
df["error_data"]=~np.isclose(df["price"]*df["quantity"],df["total_amount"])
df.loc[1,"total_amount"]=df.loc[1,"price"]*df.loc[1,"quantity"]
# print(df[df["quantity"]==0])
df=df.drop(16)

# payment_method
# print(df["payment_method"].unique())

# order_date和delivery_date
# print(df["order_date"])
df["order_date"]=pd.to_datetime(df["order_date"])
df["delivery_date"]=pd.to_datetime(df["delivery_date"])
df["delivery_date"]=df["delivery_date"].fillna(df["order_date"]+pd.Timedelta(days=2))
# print(df["order_date"],df["delivery_date"])

# is_vip
df["is_vip"]=df["is_vip"].astype(bool)

# rating
# print(df["rating"])
df["rating"]=pd.to_numeric(df["rating"])
df["rating"]=df["rating"].fillna(df["rating"].mean()).astype(int)
# print(df["rating"])

# comment
print(df["comment"].isnull().sum())
df["comment"]=df["comment"].fillna("暂无评论")

df=df.drop("order_id",axis=1)
df=df.drop("user_id",axis=1)

# print(df.info())

# 输出数据
df.to_csv('clean_data.csv',index=False)

# 可视化

plt.rcParams["font.sans-serif"]=["SimHei","Arial Unicode MS"]# 设置黑色字体渲染，后面设置备选
plt.rcParams["axes.unicode_minus"]=False# 解决-显示为方块的问题

# 男女消费比例
plt.figure(figsize=(8,6))#创建新画布
all_gender=df["gender"].value_counts(ascending=False)
all_gender.plot(kind="pie",color="green",autopct="%1.1f%%",startangle=90)# autopct自动显示百分比标签，并设置小数，startangle设置起始角度
plt.title("不同性别消费比例")
plt.ylabel("")
plt.tight_layout()# 自动调整子图间距和边距，防止重叠
plt.savefig("男女消费比例.png",dpi=300)# 保存图片方式，分辨率
plt.show()
plt.close()

# 不同城市消费情况
plt.figure(figsize=(8,6))
all_city=df.groupby("city")["total_amount"].sum().sort_values(ascending=False)
all_city.plot(kind="bar",color="red")
plt.title("不同城市消费情况")
plt.xlabel("city")
plt.ylabel("total_amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("不同城市消费情况.png",dpi=300)
plt.show()
plt.close()

# 不同种类物品销售数量情况
plt.figure(figsize=(8,6))
all_category=df.groupby("category")["quantity"].sum().sort_values(ascending=False)
all_category.plot(kind="bar",color="red")
plt.title("不同种类物品销售数量情况")
plt.xlabel("category")
plt.ylabel("quantity")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("不同种类物品销售数量情况.png",dpi=300)
plt.show()
plt.close()
