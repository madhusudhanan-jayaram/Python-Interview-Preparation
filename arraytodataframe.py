import numpy as np
import pandas as pd

marks = np.array([[85, 90, 78, 92, 88],
                 [76, 85, 80, 79, 83]])
df = pd.DataFrame(marks, columns=['Maths', 'Science', 'English', 'History', 'Geography'], index=['Student1', 'Student2'])
print(df)