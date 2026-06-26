from data import students
from dataframe_operations import *
from utils import title

df=create_df(students)
title('Complete');print(df)
title('First Two');print(first_two(df))
title('Age');print(age_column(df))
title('Last Student');print(last_student(df))
title('Last Name');print(last_name(df))
df.to_csv('data/students.csv',index=False)
