import pandas as pd
import numpy as np

class BivariateClass():
    
    @staticmethod
    def QualQuan(dataset):
        Quan, Qual = [], []
        for columnName in dataset.columns:
            dataset[columnName] = pd.to_numeric(dataset[columnName], errors='ignore')
        for columnName in dataset.columns:
            if dataset[columnName].dtypes == 'O':
                Qual.append(columnName)
            else:
                Quan.append(columnName)
        return (Qual, Quan)