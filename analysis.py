import pandas as pd
import psycopg2

# 1. DATABASE CONNECTION (Bu kısım 'conn' değişkenini oluşturur)
try:
    conn = psycopg2.connect(
        host="localhost",
        database="BookStoreDB",
        user="postgres",
        # Security Note: Use environment variables for sensitive info
        password = "YOUR_DB_PASSWORD" # Change this before pushing to GitHub
    )
    print("Bağlantı başarılı!")
except Exception as e:
    print(f"Hata: {e}")

# 2. SQL QUERY
sql_query = """
SELECT 
    b.book_id, 
    b.title, 
    b.genre, 
    b.price, 
    a.first_name || ' ' || a.last_name AS author_name
FROM Books b
JOIN Authors a ON b.author_id = a.author_id;
"""

# 3. FETCH DATA (Burada 'conn' değişkenini kullanıyoruz)
df = pd.read_sql_query(sql_query, conn)

# 4. SHOW RESULTS
print(df.head())

import seaborn as sns
import matplotlib.pyplot as plt

# 1. Grafik stilini ayarlayalım (Professional look)
sns.set_theme(style="whitegrid")

# 2. Bir Bar Plot (Sütun Grafiği) oluşturalım: Türe göre ortalama fiyatlar
plt.figure(figsize=(10, 6))
bar_plot = sns.barplot(data=df, x='genre', y='price', palette='viridis', ci=None)

# 3. İngilizce Başlık ve Etiketler (CV ve GitHub için önemli)
plt.title('Average Book Price by Genre', fontsize=16)
plt.xlabel('Book Genre (Category)', fontsize=12)
plt.ylabel('Average Price ($)', fontsize=12)

# Grafiği göster
plt.show()

# Gruplandırma işlemi (Aggregation)
# Group by genre and calculate count and sum of price
analysis = df.groupby('genre').agg(
    total_books=('book_id', 'count'),
    average_price=('price', 'mean'),
    total_revenue=('price', 'sum')
)

print("\n--- Summary Analysis ---")
print(analysis)
