import matplotlib.pyplot as plt

# Population data
populations = [2000, 5000, 900, 10000]
land_names = ['Null land', 'Ghost land', 'Shking land', 'Minecraft land']

# Create a pie chart
plt.pie(populations, labels=land_names, autopct='%1.1f%%', startangle=140)


#plt.axis('equal')

# Add a title
plt.title('Population Distribution')

# Add a legend
plt.legend(land_names, title='Land Names', loc='upper right')

# Display the pie chart with legend
plt.show()