from transformers import pipeline  

# This will download and cache the model  
qa_pipeline = pipeline("question-answering", model="distilbert-base-uncased-distilled-squad")  

print("Model downloaded successfully!")
