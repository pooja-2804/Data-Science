# #PACKAGES
# #numpy
# import numpy as np
# arr=np.array([10,20,30])
# print(arr)
# z=np.zeros(5)
# print(z)
# o=np.ones(5)
# print(o)
# ar=np.arange(1,10,2)w
# print(ar)

# ls=np.linspace(1,10,2)
# print(ls)

# ls=np.linspace(1,10,4)
# print(ls)
# arr=np.arange(1,7)
# print(arr)
# newarr=arr.reshape(3,2)
# print(newarr)
# print(newarr.ndim)
# arr=np.array([[1,2,3],[4,5,6]])
# print(arr.ndim)
# arr=np.arange(1,10)
# newarr=arr.reshape(3,3)
# print(newarr)
# print(newarr.ndim)
# arr=np.arange(1,10)
# print(arr.size)
# print(arr.dtype)
# print(sum(arr))
# print(max(arr))
# print(min(arr))
# print(arr.mean())
# print(arr.view())
# print(arr.copy())
 #arr=np.sqrt(arr)
# print(arr)
# arr=np.unique([2,4,6,8,6])
# print(arr)
# arr2=np.sort([2,5,7,1])
# print(arr2)
#copy and view
# a=np.array([1,2,3])
# b=a.view()
# c=a.copy()
# a[0]=95
# print(b)
# print(c)
# a=np.array([1,2,3])
# b=a.view()
# c=a.copy()
# print(b)
# print(c)

import pandas as pd
# data = {"Name": ["Pooja", "Anu"], "Age": [20, 21]}
# df = pd.DataFrame(data)
# print(df)
# import pandas as pd
# s=pd.Series([10,20,30])
# print(s)

# s1=pd.Series([100,200,300],index=["Jaya","Vicky","banu"])
# print(s1)

# s1=pd.Series([100,200,300],index=["Jaya","Vicky","banu"])
# print(s1["Vicky"])

# s3=[[1,2,3],[4,5,6],[7,8,9]]
# df=pd.DataFrame(s3)
# print(df)

 #data={
#     "Name":["Jaya","Subra","vicky"],
#     "Age":[20,20,20],
#     "Salary":[50000,20000,20000]
# }#
# df=pd.DataFrame(data)
# print(df["Salary"])
# print(df.loc[0])
# print("======================================")
# print(df.loc[1])
# print("======================================")
# print(df.loc[2])
# print("======================================")

# data={
#     "Name":["Jaya","Subra","vicky"],
#     "Age":[20,20,20],
#     "Salary":[50000,20000,20000]
# }
# df=pd.DataFrame(data)
# df.head()
# print(df)
# print(df.tail())
# print(df.shape)
# print(df.columns)
# print(df.info())


# data={
#     "Dept":["CSE","ECE","IT","ECE"],
#     "Salary":[50000,60000,70000,80000]
# }


# df=pd.DataFrame(data)
# print(df)
# res=df.groupby("Dept")["Salary"].sum()
# print(res)

# df=pd.DataFrame(data)
# print(df)
# result=df.groupby("Dept")["Salary"].mean()
# print(result)
# result=df.groupby("Dept")["Salary"].sum()
# print(result)
# print(df.groupby("Dept").agg({"Salary":["min","max","sum","mean"]}))