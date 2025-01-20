import requests
from retrieval_system.retrieval import retrieve_faq
from llm.generate_response import generate_response

# Simulated user queries
user_query_1 = "Find me wireless headphones under $100."
product_response = "Here are some wireless headphones under $100: Brand A ($99), Brand B ($89)."

user_query_2 = "When will my order #12345 be delivered?"
api_response = requests.get("http://127.0.0.1:5000/order_status/12345").json()
order_response = f"Your order #{api_response['order_id']} is {api_response['status']} and will be delivered by {api_response['delivery_date']}."

user_query_3 = "What’s your return policy?"
faq_answer = retrieve_faq(user_query_3)
detailed_response = generate_response(f"FAQ Answer: {faq_answer}\nProvide a detailed response:")

# Print interaction
print("Interaction:")
print(f"User: {user_query_1}\nAI: {product_response}")
print(f"User: {user_query_2}\nAI: {order_response}")
print(f"User: {user_query_3}\nAI: {detailed_response}")
