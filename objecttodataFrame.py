import numpy as np
import pandas as pd
student_details = np.array([['Jon', 25, 1995, 2016], ['Maria', 47, 1973, 2000], ['Bill', 38, 1982, 2005]], dtype=object)
df = pd.DataFrame(student_details, columns = ['Name', 'Age', 'Birth Year', 'Graduation Year'])
df['Age'] = df['Age'].astype(int)
df['Birth Year'] = df['Birth Year'].astype(int)
df['Graduation Year'] = df['Graduation Year'].astype(int)
print(df)
print (df.dtypes)
print (type(df))