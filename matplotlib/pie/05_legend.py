# delet lable of pie
import matplotlib.pyplot as plt

# Data
names = ['Me', 'Ali', 'Hossein', 'Reza']
money = [300, 200, 400, 100]
colors = ['yellow', 'red', 'purple', 'gray']  # Define custom colors

# Create a pie chart with custom colors and no labels around the chart
plt.figure(figsize=(6, 6))  # Set the figure size
plt.pie(money, autopct='%1.1f%%', startangle=140, colors=colors)  # Empty labels list

# Add a title
plt.title('Money Distribution')

# Add a legend
plt.legend(names, loc='upper right')  # 'loc' specifies the legend location

# Display the pie chart
plt.axis('equal')  # Equal aspect ratio ensures that the pie chart is circular.
plt.show()
