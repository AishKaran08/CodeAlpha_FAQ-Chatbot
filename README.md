# 🛍️ ShopEase – E-Commerce FAQ Chatbot

An intelligent, interactive FAQ chatbot designed to help customers quickly find answers to common e-commerce queries related to orders, payments, shipping, returns, refunds, and more.

Built using **Python, NLP techniques, TF-IDF, Cosine Similarity, and Streamlit**, this chatbot provides a user-friendly interface and automated customer support using a dataset of 150 frequently asked questions.

## 🌐 Live Demo

**[Try ShopEase FAQ Chatbot](https://faq-chatbot-a9clxtwwm7uxfj8tvssum5.streamlit.app/)**

## ✨ Features

- **150 FAQs:** Covers common e-commerce customer queries.
- **Intelligent Question Matching:** Uses TF-IDF vectorization and Cosine Similarity to identify relevant answers.
- **Interactive Chat Interface:** Allows customers to ask questions naturally.
- **Category-Based Navigation:** Helps users explore frequently asked questions by topic.
- **Modern UI:** Clean and responsive Neubrutalism-inspired Streamlit interface.
- **Automated Customer Support:** Provides instant answers without requiring human intervention for common queries.
- **Order Lookup Interface:** Includes an order lookup section in the sidebar.
- **Support Escalation Option:** Provides a Talk to Support interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Pandas | FAQ dataset handling |
| Scikit-learn | TF-IDF vectorization and similarity matching |
| NLP | Text preprocessing and question matching |
| Git & GitHub | Version control and project hosting |
| Streamlit Community Cloud | Application deployment |

## 📂 Project Structure

```text
FAQ-Chatbot/
│
├── gui.py              # Streamlit user interface
├── app.py              # Terminal-based chatbot
├── chatbot.py          # Chatbot question-answering logic
├── preprocessing.py    # Text preprocessing
├── faqs.csv            # Dataset containing 150 FAQs
├── requirements.txt    # Project dependencies
├── .gitignore          # Git ignored files
└── README.md           # Project documentation
```

## ⚙️ How It Works

The chatbot follows these steps to generate answers:

1. **User Input:** The customer enters a question in the chat interface.
2. **Text Preprocessing:** The input is cleaned and processed.
3. **Vectorization:** TF-IDF converts the question into numerical vectors.
4. **Similarity Calculation:** Cosine Similarity compares the user's question with existing FAQ questions.
5. **Answer Retrieval:** The chatbot identifies the most relevant FAQ and retrieves its corresponding answer.
6. **Response Generation:** The answer is displayed in the chat interface.

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/AishKaran08/FAQ-Chatbot.git
```

### 2. Navigate to the Project Folder

```bash
cd FAQ-Chatbot
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit Application

```bash
streamlit run gui.py
```

The application will open in your browser, usually at:

`http://localhost:8501`

### Run the Terminal Chatbot (Optional)

```bash
python app.py
```

## 📊 FAQ Dataset

The chatbot uses a CSV dataset (`faqs.csv`) containing 150 question-answer pairs.

The dataset covers topics such as:

- Order Tracking
- Order Cancellation
- Shipping and Delivery
- Payment Methods
- Refunds
- Returns and Exchanges
- Product Information
- Discounts and Offers
- Account Management
- Customer Support

## ☁️ Deployment

The application is deployed using **Streamlit Community Cloud** and connected to the GitHub repository.

Live Application:

**https://faq-chatbot-a9clxtwwm7uxfj8tvssum5.streamlit.app/**

Changes pushed to the GitHub `main` branch can trigger automatic redeployment.

## 🔮 Future Enhancements

- Integration with a real-time order tracking API.
- Email-based customer verification for order lookup.
- Live customer support integration.
- Multilingual chatbot support.
- Improved NLP models for better question understanding.
- Conversation analytics and feedback collection.
- Database integration for customer and order information.

## 👩‍💻 Author

**Aishwarya**

GitHub: [AishKaran08](https://github.com/AishKaran08)

## 📄 License

This project is developed for educational and portfolio purposes. You may add an open-source license if you intend to permit reuse and redistribution.

---

⭐ If you find this project useful, consider giving the repository a star!
