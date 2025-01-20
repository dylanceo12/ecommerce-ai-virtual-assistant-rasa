from transformers import AutoModelForCausalLM, AutoTokenizer
from sentence_transformers import SentenceTransformer, util
from rasa_sdk import Action
from rasa_sdk.events import SlotSet
import requests
import json

# Load the LLM (e.g., GPT-Neo)
# model_name = "EleutherAI/gpt-neo-1.3B"
model_name = "EleutherAI/gpt-neo-125M"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

# Load the retriever for RAG (e.g., SentenceTransformer)
retriever_model = SentenceTransformer("all-MiniLM-L6-v2")

# Load the knowledge base
with open("data/faq_knowledge_base.json", "r") as f:
    knowledge_base = json.load(f)


def retrieve_relevant_info(user_query: str) -> str:
    """
    Retrieve the most relevant information from the knowledge base and debug scores.
    """
    query_embedding = retriever_model.encode(user_query, convert_to_tensor=True)
    scores = {}

    for question, answer in knowledge_base.items():
        question_embedding = retriever_model.encode(question, convert_to_tensor=True)
        similarity = util.pytorch_cos_sim(query_embedding, question_embedding)
        scores[question] = similarity.item()

    # Debug: Print similarity scores for analysis
    print(f"\n[DEBUG] User Query: {user_query}")
    for question, score in scores.items():
        print(f"[DEBUG] Question: {question}, Similarity: {score}")

    # Retrieve the most relevant question
    most_relevant_question = max(scores, key=scores.get)
    most_relevant_answer = knowledge_base[most_relevant_question]

    # Debug: Print the most relevant question and score
    print(f"[DEBUG] Most Relevant Question: {most_relevant_question}, Score: {scores[most_relevant_question]}")
    return f"Question: {most_relevant_question}\nAnswer: {most_relevant_answer}"



def generate_response(prompt: str) -> str:
    """
    Generate a response using the LLM.
    """
    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(inputs["input_ids"], max_length=150, num_return_sequences=1)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)


class ActionTrackOrder(Action):
    def name(self) -> str:
        return "action_track_order"

    def run(self, dispatcher, tracker, domain):
        order_id = tracker.get_slot("order_id")
        if order_id:
            response = requests.get(f"http://127.0.0.1:5000/order_status/{order_id}")
            if response.status_code == 200:
                # Valid order
                data = response.json()
                dispatcher.utter_message(
                    text=f"Your order #{data['order_id']} is {data['status']} and will be delivered by {data['delivery_date']}."
                )
                return [SlotSet("order_status", "valid")]
            else:
                # Invalid order
                dispatcher.utter_message(
                    text="I couldn't find your order. Please check the ID and try again."
                )
                return [SlotSet("order_status", "invalid")]
        else:
            dispatcher.utter_message(text="Please provide a valid order ID.")
            return [SlotSet("order_status", "invalid")]


class ActionFAQWithRAG(Action):
    def name(self) -> str:
        return "action_faq_with_rag"

    def run(self, dispatcher, tracker, domain):
        user_question = tracker.latest_message.get("text")

        # Retrieve relevant information and print debug logs
        relevant_info = retrieve_relevant_info(user_question)

        # Check if retrieval was successful
        if "No confident match" in relevant_info:
            dispatcher.utter_message(text="I'm sorry, I couldn't find a suitable answer to your question.")
            return []

        # Construct the prompt
        prompt = (
            f"{relevant_info}\n"
            f"User Question: {user_question}\n"
            "Based on the above FAQ, generate a concise and specific response for the user."
        )

        # Debug: Print the constructed prompt
        print(f"[DEBUG] Prompt Sent to LLM:\n{prompt}")

        # Generate response using the LLM
        response = generate_response(prompt)

        # Debug: Print the generated response
        print(f"[DEBUG] Generated Response from LLM:\n{response}")

        dispatcher.utter_message(text=response)
        return []


