def analyze_responses(responses):
    results = []
    for idx, text in enumerate(responses, start=1):
        words = text.split()
        unique_words = set(word.lower().strip(".,!?") for word in words)
        results.append({
            "response_id": idx,
            "word_count": len(words),
            "unique_words": len(unique_words)
        })
    return results

if __name__ == "__main__":
    samples = ["Python is great for AI training.", "Clean data improves accuracy."]
    print(analyze_responses(samples))
      
