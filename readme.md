# **E-Commerce Virtual Assistant**

This repository contains a fully functional AI-powered virtual assistant designed for an e-commerce platform. The assistant helps users with product discovery, answering frequently asked questions (FAQs) using Retrieval-Augmented Generation (RAG), and order tracking via integration with mock APIs.

---

## **Table of Contents**

1. [Objective](#objective)
2. [Features](#features)
3. [Why Rasa?](#why-rasa)
4. [Project Architecture](#project-architecture)
5. [Setup and Installation](#setup-and-installation)
6. [Usage](#usage)
7. [Folder Structure](#folder-structure)
8. [Future Improvements](#future-improvements)

---

## **Objective**

The goal of this project is to evaluate skills in:
- Chatbot platforms and framework usage.
- Natural Language Processing (NLP) for intent classification and entity recognition.
- Retrieval-Augmented Generation (RAG) for dynamic responses.
- Integration of Large Language Models (LLMs) to enhance conversational responses.

---

## **Features**


1. **FAQs with RAG**:
   - FAQs are retrieved from a knowledge base using a SentenceTransformer model.
   - Responses are enhanced using GPT-Neo (or GPT-Neo-125M) for detailed and human-like replies.

2. **Order Tracking**:
   - Tracks the status of an order using a mock API.
   - Responds with delivery status and estimated delivery date.

3. **Dynamic Testing**:
   - Includes a simulation of user-bot interactions to test use cases.

4. **Robust NLP Pipeline**:
   - Built with Rasa, leveraging intents, entities, and dialogue management for seamless interactions.

---

## **Why Rasa?**

Rasa was chosen as the chatbot framework for the following reasons:

1. **Open Source**:
   - Unlike proprietary platforms like Dialogflow or Microsoft Bot Framework, Rasa is fully open source, giving complete control over the chatbot's architecture and customization.

2. **Flexibility**:
   - Rasa allows the integration of custom actions, APIs, and external systems, making it ideal for a complex project like this.

3. **Advanced NLP Capabilities**:
   - The DIETClassifier supports intent classification and entity recognition, which is critical for product search and order tracking.

4. **Customizability**:
   - Offers complete control over the dialogue flow with stories and rules, making it easier to adapt to specific requirements.

5. **On-Premise Hosting**:
   - Unlike other platforms, Rasa allows local hosting, ensuring data privacy and security for sensitive business data.

6. **Community Support**:
   - Rasa has an active community, extensive documentation, and pre-built examples, making it easier to troubleshoot and extend the chatbot.

---

## **Project Architecture**

### **Core Components**

1. **Rasa Framework**:
   - Manages intents, entities, and dialogue flow.
   - Configured with rules and stories for dialogue management.

2. **Custom Actions**:
   - Product recommendations, FAQ retrieval with RAG, and order tracking.

3. **LLM Integration**:
   - GPT-Neo (or GPT-Neo-125M) generates detailed conversational responses.

4. **Mock API**:
   - Simulates order tracking with endpoints defined in `api.py`.

5. **Knowledge Base**:
   - FAQs stored in `faq_knowledge_base.json` for retrieval.

---

## **Setup and Installation**

### **Requirements**
- Python 3.10 or earlier
- Rasa and its dependencies
- flask
- sentence-transformers
- transformers



### **Steps**

1. **Clone the Repository**
   ```bash
   git clone https://github.com/<your-username>/ecommerce_virtual_assistant.git
   cd ecommerce_virtual_assistant
2. **Set Up the Environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # For Windows: .venv\Scripts\activate
   pip install -r requirements.txt

3. **Train the Model**
   ```bash
   rasa train
4. **Start Services**

   - **API Server**:
     ```bash
     python api/api.py
     ```
   - **Action Server**:
     ```bash
     rasa run actions --debug
     ```
   - **Rasa Shell**:
     ```bash
     rasa shell
     ```

---

## **Usage**

### **Test Use Case**
#### **FAQ**
```plaintext
User: What is your return policy?
Bot: You can return items within 30 days of purchase.
```
### **How to Run the Bot**

#### **Shell Mode**

In shell mode, you can interact with the bot directly to test intents, entities, and responses. Run the following command:

      
      rasa shell
#### **Interactive Mode**

In interactive mode, you can train the bot dynamically by providing feedback for its predictions. This mode is useful for improving the bot's performance.

Run the following command:

      
      rasa interactive
## **Folder Structure**

```plaintext
ecommerce_virtual_assistant/
├── api/                     # Mock API for order tracking
│   ├── api.py
├── interaction/             # Simulated user interactions
│   ├── interaction.py
├── llm/                     # LLM integration
│   ├── generate_response.py
├── rasa_project/            # Rasa project files
│   ├── actions/             # Custom actions
│   │   ├── actions.py
│   ├── data/                # Training and knowledge base data
│   │   ├── faq_knowledge_base.json
│   │   ├── nlu.yml
│   │   ├── rules.yml
│   │   ├── stories.yml
│   ├── models/              # Trained Rasa model
│   ├── tests/               # Automated tests
│   │   ├── test_stories.yml
│   ├── config.yml           # NLP pipeline and policies
│   ├── domain.yml           # Intents, entities, and responses
│   ├── endpoints.yml        # Action server endpoint
├── requirements.txt         # Project dependencies
├── main.py                  # Entry point for the project
└── README.md                # Project documentation
```

## **Future Improvements**

- **Enhanced Product Filtering**:
  - Add filters for product brand, ratings, and availability to improve the user experience.

- **Multi-Turn Conversations**:
  - Enable follow-up queries for product recommendations and order tracking.

- **Channel Integrations**:
  - Deploy the bot on popular platforms like Slack, Telegram, or WhatsApp for broader accessibility.

- **Improved RAG**:
  - Expand the knowledge base with more diverse and detailed FAQs for better retrieval accuracy.

- **Real-Time Product Updates**:
  - Integrate with a live database or API to fetch real-time product information and availability.

- **Advanced Analytics**:
  - Include user behavior analytics to improve recommendations and optimize the FAQ system.
