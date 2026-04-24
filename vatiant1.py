import pandas 

class Entity:
    def __init__(self):
        self.data = pandas.read_csv('var1.csv')
        self.df = self.data.copy() 

    def __pos__(self):
        value1 = self.df.shape[0] 
        self.df = self.df.drop_duplicates()
        value2 = self.df.shape[0] 
        deletion = value1 - value2
        print(f'Количество повторяющихся строк в наборе данных: {deletion}')

    def partition(self):
        df1 = self.df[self.df['Участники гражданского оборота'] == 'юр. лицо'] 
        df2 = self.df[self.df['Участники гражданского оборота'] == 'физ. лицо']   
        
        df1.to_csv('legal.csv', index = False)
        df2.to_csv('individual.csv', index = False)
