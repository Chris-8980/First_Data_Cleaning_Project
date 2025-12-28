import pandas as pd
import numpy as np

class StudentDataCleaner:
    def __init__(self, file_path):
        self.file_path=file_path
        self.df=pd.read_csv(self.file_path)
        print("CSV File loaded succesfully")
    # Show Dataframe
    def show_data(self):
        print(self.df)

    # Removing duplicates from the dataset
    def remove_duplicates(self):
        self.df.drop_duplicates(inplace=True)

    # Handling missing values
    def missing_values(self):
        self.df["Age"].fillna(self.df["Age"].mean(), inplace=True)
        self.df["Marks"].fillna(self.df["Marks"].median(), inplace=True)
        self.df["Attendance"].fillna(self.df["Attendance"].mean(), inplace=True)

        # Dropping the rows with missing name
        self.df.dropna(subset=["Name"], inplace=True)
    
    # Identifying unusual values
    def unusual_values(self):
        mean_age = np.mean(self.df["Age"])
        std_age = np.std(self.df["Age"])

        upper_bound = mean_age + (3*std_age)
        lower_bound = mean_age - (3*std_age)

        self.df["Age"] = np.where((self.df["Age"] > upper_bound) | (self.df["Age"] < lower_bound), mean_age, self.df["Age"])
    
    # Fixing Datatypes
    def fix_datatypes(self):
        self.df["Age"] = self.df["Age"].astype(int)
        self.df["Marks"] = self.df["Marks"].astype(int)
        self.df["Attendance"] = self.df["Attendance"].astype(int)

    # Converting into excel
    def save_cleaned_csv(self):
        cleaned_path = self.file_path.replace(".csv", "_cleaned_data.csv")
        self.df.to_csv(cleaned_path, index=False)
        print("Cleaned data saved in a separate csv file")
        print(cleaned_path)

cleaner=StudentDataCleaner(r"C:\Users\Christina\Desktop\Coding\Project\Data Cleaning\raw_student_data.csv")
print("\nBefore Cleaning: ")
cleaner.show_data()
cleaner.remove_duplicates()
cleaner.missing_values()
cleaner.unusual_values()
cleaner.fix_datatypes()
print("\nAfter cleaning: ")
cleaner.show_data()
cleaner.save_cleaned_csv()