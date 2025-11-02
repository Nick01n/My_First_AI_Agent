from huggingface_hub import InferenceClient
import datetime

# Token ! 
client = InferenceClient(
    model="gpt2",
    token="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"
)

# აბრუნებს დროს
def get_current_time():
    now = datetime.datetime.now()
    return now.strftime("%H:%M:%S")

# აგენტის ფუნქცია
def simple_agent(prompt):
    # თუ მომხმარებელი ითხოვს დროს
    if "დრო" in prompt.lower() or "time" in prompt.lower():
        return f"ამჟამად დროა: {get_current_time()}"
    else:
        # სხვა შემთხვევაში, აგენტი პასუხობს მოდელის მეშვეობით
        response = client.text_generation(prompt, max_new_tokens=50)
        return response

# ტესტი
if __name__ == "__main__":
    while True:
        user_input = input("თქვენ: ")
        if user_input.lower() in ["გასვლა", "exit", "quit"]:
            print("პროგრამა დასრულდა.")
            break
        answer = simple_agent(user_input)
        print("🤖 აგენტი:", answer)
