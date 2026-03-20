# 🤖 Customer Support Query Evaluation using LLM

## 📌 About This Project

In this project, I worked on evaluating how a Large Language Model (LLM) responds to common customer support queries.

I used two different prompting techniques:

* **Zero-Shot Prompting**
* **One-Shot Prompting**

Then, I compared the responses and evaluated them based on quality.

## 🎯 Objective

The main goal of this project is:

* To understand how LLMs respond to customer queries
* To compare Zero-Shot and One-Shot prompting
* To evaluate responses using proper metrics

## ⚙️ Tools I Used

* **Model:** llama3.2:3b
* **Platform:** Ollama
* **System:** Windows

## 📂 Project Structure

offline-chatbot
│
├── prompts
│   ├── zero_shot_template.txt
│   └── one_shot_template.txt
│
├── eval
│   └── results.md
│
├── chatbot.py
├── setup.md
├── report.md
└── README.md

## 🚀 How I Did This Project

### Step 1: Setup

* Installed Ollama
* Downloaded the model using:

ollama pull llama3.2:3b

### Step 2: Running the Model

ollama run llama3.2:3b

### Step 3: Generating Responses

For each customer query:

* I first gave a **direct question (Zero-Shot)**
* Then I gave a **question with an example (One-Shot)**

### Step 4: Evaluation

I evaluated each response based on:

* **Relevance** – Does it answer the question?
* **Coherence** – Is it clear and understandable?
* **Helpfulness** – Is it useful to the user?

Each metric was scored from **1 to 5**.

## 📊 What I Observed

* One-Shot responses were:

  * More clear
  * More structured
  * More helpful

* Zero-Shot responses:

  * Were good but sometimes asked more questions
  * Less direct compared to One-Shot

## 🏆 Conclusion

From my evaluation, I found that:

👉 **One-Shot Prompting gives better results**
because it provides clearer and more useful answers for customer support queries.

## ✅ Project Status

* ✔️ Setup completed
* ✔️ Model executed successfully
* ✔️ Responses generated
* ✔️ Evaluation completed
* ✔️ Report prepared

## 📌 Final Note

This project helped me understand:

* How prompting techniques affect LLM responses
* How to evaluate AI-generated answers properly

## Author
Sunkara Sowmya
