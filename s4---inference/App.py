import numpy as np
import pandas as pd
import joblib



class App:
    def __init__(self, mode=None):
        if not mode in ("customer-segmentation", "product-Recommendation"): return
        from sklearn.pipeline import Pipeline

        self.__MODE__       = None
        self.__PIPELINE__   = None

        if mode == "customer-segmentation":
            self.__MODE__ = mode
            # loading joblib files
            scaler = joblib.load(r"../s3---model/rfmScaler.joblib")
            kmeans = joblib.load(r"../s3---model/rfmKmeans.joblib")
            # creating pipeline
            self.__PIPELINE__ = Pipeline([
                ('scaler', scaler),
                ('kmeans', kmeans)
            ])

        if mode == "product-Recommendation":
            self.__MODE__ = mode
            # loading joblib files
            self.itemsSimilarities = joblib.load(r"../s3---model/itemsSimilarities.joblib")






    def classifyCustomer(self, **data):
        if self.__MODE__ != "customer-segmentation": 
            return None
        
        recency   = data.get('recency'  , 0)
        frequency = data.get('frequency', 0)
        monetary  = data.get('monetary' , 0.0)

        segments = { 
            0: 'Regular', 
            1: 'Best', 
            2: 'High-Value', 
            3: 'at-Risk' 
        }
        
        parameters = pd.DataFrame(
            [[recency, frequency, monetary]], 
            columns=['Recency','Frequency','Monetary']
        )
        
        sID = self.__PIPELINE__.predict(parameters)[0]

        return segments.get(sID, 'Unknown')        
        




    def recommendByProduct(self, product: str, limit: int = None):
        if self.__MODE__ != "product-Recommendation": 
            return None
        if limit == None : limit = 1
        if product not in self.itemsSimilarities.columns: return None
        recommendation = self.itemsSimilarities[product].sort_values(ascending=False)
        recommendation = recommendation.drop(product)
        return recommendation.head(limit)





if __name__== "__main__":
    app = App("customer-segmentation")
    seg = app.classifyCustomer(recency=10, frequency=20, monetary=30)
    print(seg, "\n\n")

    app = App("product-Recommendation")
    recommendation = app.recommendByProduct("DOORMAT UNION JACK GUNS AND ROSES", 5)
    print(recommendation)









