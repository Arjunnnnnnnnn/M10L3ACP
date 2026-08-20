import matplotlib.pyplot as plt

weeks=['Week 1', 'Week 2', 'Week 3', 'Week 4']
savings=[500,2000,1345,990]

plt.plot(weeks,savings,color='aqua', linewidth=1, marker='o', mfc='blue')
plt.title('Monthly Savings')
plt.xlabel('Weeks -->')
plt.ylabel('Savings -->')
plt.grid(True)
plt.show()

plt.bar(weeks,savings,color='orange')
plt.title('Monthly Savings')
plt.xlabel('Weeks -->')
plt.ylabel('Savings -->')
plt.grid(True)
plt.show()
