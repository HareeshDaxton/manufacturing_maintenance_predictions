from src.data_preprocessing.preprocessing import DataProcessing
from src.model_training.training import ModelTraining

if __name__=="__main__":
    processor = DataProcessing("artifacts/raw/data.csv" , "artifacts/processed")
    processor.run()

    trainer = ModelTraining("artifacts/processed/" , "artifacts/models/")
    trainer.run()