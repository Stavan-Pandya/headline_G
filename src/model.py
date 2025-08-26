from transformers import BartForConditionalGeneration, BartTokenizer

# Load pretrained model
tokenizer = BartTokenizer.from_pretrained("facebook/bart-large-cnn")
model = BartForConditionalGeneration.from_pretrained("facebook/bart-large-cnn")

def generate_headline(text: str) -> str:
    """Generate a headline for given text/article."""
    inputs = tokenizer([text], return_tensors="pt", truncation=True, max_length=512)
    summary_ids = model.generate(
        inputs["input_ids"],
        max_length=30,
        min_length=5,
        length_penalty=2.0
    )
    return tokenizer.decode(summary_ids[0], skip_special_tokens=True)
