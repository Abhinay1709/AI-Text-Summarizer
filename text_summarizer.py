from transformers import pipeline

def summarize_text(text):
    """
    Summarizes the given text using a pre-trained Hugging Face model.

    Args:
        text (str): The input text to be summarized.

    Returns:
        str: The generated summary.
    """
    try:
        # Load the summarization model from HuggingFace
        summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
        summary = summarizer(text, max_length=130, min_length=30, do_sample=False)
        return summary[0]['summary_text']
    except Exception as e:
        print(f"Error during summarization: {e}")
        return "Summary generation failed."

if __name__ == "__main__":
    print("\n📘 Text Summarization Tool")
    print("Enter or paste a long article or paragraph below.")
    print("Press ENTER twice to finish and generate summary.\n")

    # Read multiline input
    input_text = ""
    while True:
        line = input()
        if line.strip() == "":
            break
        input_text += line + " "

    if input_text.strip():
        print("\n🔍 Generating Summary...\n")
        result = summarize_text(input_text)
        print("📝 Summary:\n")
        print(result)
    else:
        print("❗ No text entered.")