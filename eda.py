import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from scipy.stats import jarque_bera , normaltest

from ucimlrepo import fetch_ucirepo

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

class Eda:

    def __init__(self, df):
        self.df = df

    def info(self):

        describe = self.df.describe()

        shape = self.df.shape

        missing = pd.isnull(self.df).sum()

        colonne = self.df.columns

        return {
            'describe' : describe.to_dict(),
            'n_righe, n_colonne': shape,
            'missing' : missing.to_dict(),
            'variabili' : colonne.to_list()
        }

    def qq(self, colonna):
        plt.figure(figsize=(8, 6))

        stats.probplot(
            self.df[colonna].dropna(),
            dist="norm",
            plot=plt
        )

        plt.title(f'QQ Plot - {colonna}')

        plt.grid(True)

        plt.show()



    def corrplot(self, colonne):

        correlation_matrix = self.df[colonne].corr()

        plt.figure(figsize=(10, 8))

        sns.heatmap(
            correlation_matrix,
            annot=True,
            cmap='coolwarm',
            fmt='.2f'
        )

        plt.title('Correlation Plot')

        plt.show()


    def boxplot(self, colonna):

        plt.figure(figsize=(10, 6))

        sns.boxplot(data=self.df[colonna])

        plt.title('Boxplot')

        plt.xticks(rotation=45)

        plt.show()



    def jarque_bera_test(self, colonna):
        stat, pvalue = jarque_bera(
            self.df[colonna].dropna()
        )
        return {
            "test": "Jarque-Bera",
            "colonna": colonna,
            "statistica": float(round(stat, 4)),
            "pvalue": float(round(pvalue, 10)),
            "normale": bool(pvalue > 0.05)
        }

    def normal_test(self, colonna):# d'agostino pearson
        data = self.df[colonna].dropna()

        stat, pvalue = normaltest(data)

        return {
            "test": "D'Agostino-Pearson",
            "colonna": colonna,
            "statistica": float(stat),
            "pvalue": float(pvalue),
            "normale": bool(pvalue > 0.05)
        }

    def hist(self , colonna):

        plt.figure(figsize=(10, 6))

        sns.histplot(data=self.df[colonna])

        plt.title('istogramma')

        plt.xticks(rotation=45)

        plt.show()





df_quant = df.select_dtypes(include='number')
X_quant = df_quant.columns.tolist()


#print(X_quant)
#print(df_quant.head())

#print(Eda(df).qq('age'))
#print(Eda(df).corrplot(X_quant))
#print(Eda(df).boxplot('age'))
print(Eda(df).hist('age'))