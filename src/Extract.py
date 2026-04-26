import pandas as pd
import requests

from pymongo import MongoClient


class Extraction:
    def __init__(self):
        pass


    def get_csv(self, path = "", separator = ""):
        df = pd.read_csv(path, sep=separator)

        if self.validar(df):
            return df
    
    def validar(self, df=pd.DataFrame()):
        if len(df) > 0:
            return True
        return False
    
    def getXlsx(self, path):
        df = pd.read_excel(path)
        if self.validar(df):
            return df
        

    def getApi(self, url):
        try:
            response = requests.get(url)

            if response.status_code == 200: #para el get me dicec: bien ya lo lei, 201 bien y lo cree
                data = response.json()
                return pd.DataFrame(data)
            else:
                print(f"Error codigo: {response.status_code}")
                return None
            
        except requests.exceptions.RequestException as e:
                print(f"Error codigo: {e}")
                return None
        

    def concectarMongo(self, uri, database):
        try:
            client = MongoClient(uri)
            db = client[database]
            db.list_collection_names()
            print(f"Exito a bd {database}")
            return db

        except ConnectionError as e:
            print(e)
            return None
        

    
            