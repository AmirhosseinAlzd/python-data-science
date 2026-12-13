#teach autopct , startangle , title
import matplotlib.pyplot as plt

# Data
names = ['Me', 'Ali', 'Hossein', 'Reza']
money = [300, 200, 400, 100]

# Create a pie chart
plt.pie(money, labels=names, autopct='%1.1f%%', startangle=90)

# Add a title
plt.title('Money Distribution')

# Display the pie chart
plt.show()

