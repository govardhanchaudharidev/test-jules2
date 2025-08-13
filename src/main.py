from llama_cpp import Llama

# Download the model from Hugging Face
# Using a small model for demonstration purposes
llm = Llama.from_pretrained(
    repo_id="Qwen/Qwen2-0.5B-Instruct-GGUF",
    filename="*q8_0.gguf",
    verbose=False
)

# Generate text
output = llm(
      "Q: Name the planets in the solar system? A: ",
      max_tokens=32,
      stop=["Q:", "\n"],
      echo=True
)

# Print the output
print(output)
