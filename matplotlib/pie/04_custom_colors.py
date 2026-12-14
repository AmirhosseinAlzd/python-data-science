# colors
import matplotlib.pyplot as plt

# Data
names = ['Me', 'Ali', 'Hossein', 'Reza']
money = [300, 200, 400, 100]
colors = ['yellow', 'red', 'purple', 'gray']  # Define custom colors

# Create a pie chart with custom colors
plt.figure(figsize=(6, 6))  # Set the figure size
plt.pie(money, labels=names, autopct='%1.1f%%', startangle=140, colors=colors)

# Add a title
plt.title('Money Distribution')

# Display the pie chart
plt.axis('equal')  # Equal aspect ratio ensures that the pie chart is circular.
plt.show()
