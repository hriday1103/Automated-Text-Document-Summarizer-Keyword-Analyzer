from collections import Counter 
import re 

document_text = """
Machine learning is a branch of artificial intelligence focused on building systems that learn from data.
Machine learning algorithms use historical data as input to predict new output values. 
Data science relies heavily on machine learning to uncover deep patterns within complex datasets.
Artificial intelligence and machine learning are transforming modern technical industries rapidly.
"""

lowercase_text = document_text.lower()

clean_text = re.sub(r'[^\w\s]','', lowercase_text)

words_list = clean_text.split()

stop_words = {'is', 'a', 'of', 'on', 'that', 'from', 'to', 'as', 'and', 'are', 'within', 'in', 'the'}

meaningful_words = [word for word in words_list if word not in stop_words]
word_counts = Counter(meaningful_words)
top_keywords = word_counts.most_common(3)

print("--- Automated Document Intellience Report---")
print(f"Total Word Count (Raw): {len(words_list)}")
print(f"Total Unique Keywords: {len(word_counts)}")
print("\nTop 3 Defining Keywords in the Document:")
for word, frequency in top_keywords:
    print(f"• {word.capitalize()}: Mentioned {frequency} times")
