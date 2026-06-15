import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


pop_data=[np.random.randint(10,100) for i in range(10000)]

pop_table=pd.DataFrame({"pop_data":pop_data})


# graph of population data 
sns.kdeplot(data=pop_table,x='pop_data')
plt.show()



# finding mean
sample_mean=[]
for no_sample in range(50):
    sample_data=[]
    for data in range(500):
        sample_data.append(np.random.choice(pop_data))
    sample_mean.append(np.mean(sample_data))    

print(np.mean(sample_mean))


#graph look like normal distribution graph (bell shaped)
sample_mean_table=pd.DataFrame({"sample_mean":sample_mean})
sns.kdeplot(data=sample_mean_table,x='sample_mean')
plt.show()