from urllib import request
from sklearn.ensemble import RandomForestClassifier
import pandas as pd
import matplotlib.pyplot as plt

print("for line graph type 1")
print("for bar graph type 2")
print("for scatter graph type 3")
print("for pie graph type 4")

a = pd.read_csv("cd.csv")
x =  a[["Country","Year"]]

x = pd.get_dummies(x, columns=['Country'], drop_first=False)

a["result"]= a["Pollution"]<33
y = a["result"]
model = RandomForestClassifier(n_estimators=100)
model.fit(x,y)
graph_type = input("Enter graph type (1/2/3/4): ")

if graph_type == "1":
  
    if 'Year' in x.columns:
        plt.plot(x['Year'], y)
        plt.xlabel("Year")
    else:
        print("Warning: 'Year' column not found for plotting line graph. Plotting index vs y instead.")
        plt.plot(y.index, y)
        plt.xlabel("Index")
    plt.title("Line Graph of Pollution Results")
    plt.ylabel("Pollution < 33 (True/False)")
    plt.show()



elif graph_type == "2":
    if 'Year' in a.columns:
        yearly_avg_result = a.groupby('Year')['result'].mean()
        plt.bar(yearly_avg_result.index, yearly_avg_result.values)
        plt.xlabel("Year")
        plt.ylabel("Average Pollution < 33 (True/False)")
        plt.title("Bar Graph of Average Pollution Results by Year")
    else:
        print("Warning: 'Year' column not found for plotting bar graph. Plotting counts of result instead.")
        result_counts = y.value_counts()
        plt.bar(result_counts.index.astype(str), result_counts.values)
        plt.xlabel("Pollution < 33 (True/False)")
        plt.ylabel("Count")
        plt.title("Bar Graph of Pollution Result Counts")
    plt.show()
    


elif graph_type == "3":
   
    if 'Year' in x.columns:
        plt.scatter(x['Year'], y)
        plt.xlabel("Year")
    else:
        print("Warning: 'Year' column not found for plotting scatter graph. Plotting index vs y instead.")
        plt.scatter(y.index, y)
        plt.xlabel("Index")
    plt.title("Scatter Graph of Pollution Results")
    plt.ylabel("Pollution < 33 (True/False)")
    plt.show()

elif graph_type == "4":
    counts = y.value_counts()
    labels = counts.index.map(lambda b: 'Pollution < 33' if b else 'Pollution >= 33')
    plt.pie(counts, labels=labels, autopct='%1.1f%%', startangle=90)
    plt.title("Distribution of Pollution Levels")
    plt.show()