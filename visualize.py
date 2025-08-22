import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def visualize_laptops(data):
    df = pd.DataFrame(data)
    sns.scatterplot(data=df, x="Rating", y="Price")
    plt.title("Laptop Price vs Rating")
    plt.xlabel("Rating (Stars)")
    plt.ylabel("Price ($)")
    plt.show()