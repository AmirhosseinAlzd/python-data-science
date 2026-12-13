import matplotlib.pyplot as plt
import numpy as np

# Data for three people
chars = ['Null', 'warden', 'viden']
Arm = [100, 70, 50]
head = [70, 100, 10]
leg = [50, 10, 5]

# Set the width of each bar
bar_width = 0.2

# Create an array of equally spaced x values for the bars
x = np.arange(len(chars))

# Create the bar charts
plt.bar(x - bar_width, Arm, width=bar_width, label='Arm', color='g')
plt.bar(x, head, width=bar_width, label='Head', color='r')
plt.bar(x + bar_width, leg, width=bar_width, label='Leg', color='b')

# Set x-axis labels and tick positions
plt.xticks(x, chars)

plt.xlabel('Chars')
plt.ylabel('Power')
plt.title('Three Idiom')

# Display the legend
plt.legend()

# Show the plot
plt.show()
