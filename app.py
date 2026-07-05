
from services.sentiment_service import analyze_sentiment

def run_sentiment_analysis_byGrok():
    print("--- Sentiment Analysis ---")
    print("Enter 'exit' to quit.")
    while True:
        try:
            text = input("\nEnter text to analyze: ")
            if text.lower() == 'exit':
                break
            if not text.strip():
                print("Error: Input cannot be empty.")
                continue
            
            print("Analyzing...")
            result = analyze_sentiment(text)
            print("\nResult:")
            for key, value in result.items():
                print(f"{key.capitalize()}: {value}")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    run_sentiment_analysis_byGrok()

