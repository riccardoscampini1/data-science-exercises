import pandas as pd
import numpy as np

from ucimlrepo import fetch_ucirepo
'''
# fetch dataset
adult = fetch_ucirepo(id=2)

# data (as pandas dataframes)
X = adult.data.features
y = adult.data.targets

# metadata
#print(adult.metadata)

# variable information
#print(adult.variables)


df = pd.concat([X,y], axis = 1)
#print(df.head())
'''
class MValue:

    def __init__(self,df):
        self.df = df


    def printMValues(self):

        return self.df.isnull().sum()

    def printMData(self):
        missing_data = self.df[self.df.isnull().any(axis=1)]

        return missing_data


    def plotMV(self):

        import matplotlib.pyplot as plt

        missing = (self.df.isnull().sum()/len(self.df))*100

        plt.figure(figsize=(10, 5))
        plt.bar(missing.index, missing.values)
        plt.title('% Missing Values per Colonna')
        plt.xlabel('Colonne')
        plt.ylabel('% Missing Values')
        plt.xticks(rotation=45)
        plt.tight_layout()

        return plt.show()

    def imputation(self, colonne : list, metodo):

        for colonna in colonne:

            if metodo == 'mean':

                valore = self.df[colonna].mean()

            elif metodo == 'median':

                valore = self.df[colonna].median()

            elif metodo == 'mode':

                valore = self.df[colonna].mode()[0]

            else:
                return {
                    "errore": "metodo non valido"
                }

            self.df[colonna] = self.df[colonna].fillna(valore)

        return self.df

'''
df_no_missing = MValue(df).imputation(['occupation'] , 'mode')
print(MValue(df_no_missing).plotMV())
#print(ds.printMV())
'''