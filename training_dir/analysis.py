from database.connection import Database
import pandas as pd

class Analysis:

    def __init__(self):
        self.db = Database()      # Create Database object
        self.cursor = self.db.cursor()

    def retriever(self):

        query = "SELECT * FROM Observations"

        self.cursor.execute(query)

        rows = self.cursor.fetchall()

        columns = [desc[0] for desc in self.cursor.description]

        df = pd.DataFrame(rows, columns=columns)

        return df
    
    def headrow(self):
          
          self.ret = self.retriever()

          hrow =  self.ret.head()
          
          return hrow
    


if __name__ == "__main__":
         
            dataframe = Analysis()
            print(dataframe.headrow())