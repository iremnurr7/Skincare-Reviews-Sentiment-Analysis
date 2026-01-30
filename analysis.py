from textblob import TextBlob
import pandas as pd

# Örnek Müşteri Yorumları (Gerçek hayatta bu veriyi çekiyoruz)
reviews = [
    "I absolutely love this moisturizer! It saved my dry skin.",
    "The packaging was damaged and the product smells weird.",
    "Decent product but a bit too expensive for the size.",
    "Best serum I have ever used, highly recommend!",
    "Caused a breakout, not for sensitive skin."
]

print("Analyzing Customer Sentiment...")
results = []

for review in reviews:
    analysis = TextBlob(review)
    polarity = analysis.sentiment.polarity
    
    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
        
    results.append([review, sentiment, polarity])

# Sonuçları Göster
df = pd.DataFrame(results, columns=["Review", "Sentiment", "Score"])
print(df)

# Raporu Kaydet
df.to_csv("sentiment_report.csv", index=False)