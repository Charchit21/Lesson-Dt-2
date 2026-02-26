import pandas as py
import numpy as np

Exam_Data = {'name': ['Anthony', 'Dime', 'Mike', 'Dave', 'Laura', 'Jayson', 'Susy', 'Rahul', 'Mickal', 'Tyler'],
             'score': [12.5, 13, 14, np.nan, 16, 6, 7, 17,np.nan, 20],
             'attempts': [2,6, 4, 8 ,1 ,8 ,3 ,4 ,7 ,2 ],
             'Qualify': ['yes', 'no', 'yes','yes','yes','no','yes', 'yes', 'no','yes']}
lables = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i','j']
df = py.DataFrame(Exam_Data , index=lables)
print(df.info())