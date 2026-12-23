# 🛒 CartEase – E-Commerce FAQ Chatbot

CartEase is FAQ chatbot designed to provide quick and accurate answers to common customer queries related to online shopping. It helps customers find information about orders, payments, delivery, cancellations, returns, and other shopping-related topics.

Built using Python and Natural Language Processing (NLP), CartEase uses TF-IDF vectorization and cosine similarity to identify the most relevant answers from a dataset of 150 frequently asked questions.

## ✨ Features

- **FAQs:** Covers a wide range of e-commerce customer queries.
- **Intelligent Question Matching:** Uses TF-IDF and cosine similarity to find relevant answers.
- **Interactive Chat Interface:** User-friendly interface built with Streamlit.
- **Category-Based Navigation:** Helps users explore different FAQ topics.
- **Order Lookup Interface:** Provides an interface for order-related queries.
- **Customer Support Option:** Includes an option to reach customer support.
- **Real-Time Responses:** Provides quick answers without manually searching through FAQs.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- Natural Language Processing (NLP)
- TF-IDF Vectorization
- Cosine Similarity

## 📂 Project Structure

```text
FAQ-Chatbot/
│
├── app.py              # Terminal-based chatbot
├── gui.py              # Streamlit web interface
├── chatbot.py          # FAQ matching and chatbot logic
├── preprocessing.py    # Text preprocessing functions
├── faqs.csv            # Dataset containing 150 FAQs
├── requirements.txt    # Project dependencies
└── .gitignore          # Git ignored files
```

## ⚙️ How It Works

1. The user enters a question in the chatbot.
2. The input is preprocessed to prepare it for comparison.
3. TF-IDF converts the FAQ questions into numerical vectors.
4. Cosine similarity compares the user's question with the stored FAQ questions.
5. The chatbot identifies the most relevant matching FAQ.
6. The corresponding answer is displayed to the user.

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/AishKaran08/CodeAlpha_FAQ-Chatbot.git
```

### 2. Navigate to the Project Folder

```bash
cd CodeAlpha_FAQ-Chatbot
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run gui.py
```

The application will open in your default browser.

### 5. Run the Terminal Chatbot (Optional)

```bash
python app.py
```

## 🌐 Live Demo

Try CartEase here:

https://faq-chatbot-cartease.streamlit.app/

## 🎯 Project Objective

The main objective of CartEase is to simplify customer support for e-commerce platforms by automating responses to frequently asked questions. It reduces the effort required to find basic shopping information and provides customers with a simple, accessible support experience.

## 🔮 Future Enhancements

- Integration with a real-time order tracking system.
- Database connectivity for customer and order information.
- Improved NLP techniques for better question understanding.
- Multi-language customer support.
- Integration with live customer support agents.

## 👩‍💻 Developed With

Developed as a Python-based e-commerce FAQ chatbot project using NLP and Streamlit.
