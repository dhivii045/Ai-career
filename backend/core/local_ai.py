import torch
from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM

class LocalAdviser:
    def __init__(self):
        print("Loading AI Model (TinyLlama)... This may take a while on first run.")
        self.model_id = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
        
        # Check for GPU (CUDA)
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"Using device: {self.device}")

        # Load Tokenizer
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_id)

        # Load Model (Quantized if possible, but basic loading for compatibility)
        self.model = AutoModelForCausalLM.from_pretrained(
            self.model_id,
            torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
            device_map="auto" if self.device == "cuda" else None,
            low_cpu_mem_usage=True
        )

        if self.device == "cpu":
            self.model.to("cpu")

        print("AI Model Loaded Successfully!")

    def generate_response(self, user_message: str, history: list = None) -> str:
        # Construct simplified prompt for TinyLlama
        messages = [
            {"role": "system", "content": "You are a helpful and encouraging AI Education Adviser. Your goal is to help students learn effectively. Be concise and practical."},
        ]
        
        if history:
            # Add last few messages for context (simple history)
            for msg in history[-4:]: 
                messages.append({"role": msg["role"], "content": msg["content"]})
        
        messages.append({"role": "user", "content": user_message})

        # Format with chat template
        prompt = self.tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)

        inputs = self.tokenizer(prompt, return_tensors="pt").to(self.device)

        # Generate
        outputs = self.model.generate(
            **inputs, 
            max_new_tokens=200, 
            do_sample=True, 
            temperature=0.7, 
            top_k=50, 
            top_p=0.95
        )

        response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        # Extract only the assistant's part (naive split for TinyLlama template)
        # The prompt is repeated in output, so we need to cut it.
        response = response[len(prompt):].strip() # This might need adjustment based on exact behavior
        
        # Fallback if cutting fails
        if "<|assistant|>" in response:
             response = response.split("<|assistant|>")[-1].strip()

        return response

# Singleton instance
adviser_ai = LocalAdviser()
