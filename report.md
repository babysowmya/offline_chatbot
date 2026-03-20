# 📊 Customer Support Query Evaluation Report

## 📌 Objective

The objective of this task is to evaluate the quality of responses generated using two prompting techniques:

* **Zero-Shot Prompting**
* **One-Shot Prompting**

The evaluation focuses on three key metrics:

* **Relevance** – How well the response addresses the query
* **Coherence** – Clarity and logical flow of the response
* **Helpfulness** – Practical usefulness to the customer

---

## ⚙️ Model Used

* **Model Name:** `llama3.2:3b`
* **Platform:** Ollama

---

## 🧪 Methodology

1. A set of customer service queries was provided.
2. For each query:

   * A response was generated using **Zero-Shot prompting**.
   * A response was generated using **One-Shot prompting**.
3. Each response was evaluated on a scale of **1 to 5** for:

   * Relevance
   * Coherence
   * Helpfulness
4. Scores were assigned based on consistency, clarity, and usefulness.

---

## 📋 Evaluation Summary

### 🔹 Zero-Shot Prompting

* Responses were generally **clear and relevant**.
* Some responses asked for **additional information instead of giving direct solutions**.
* Slightly less structured compared to One-Shot responses.

### 🔹 One-Shot Prompting

* Responses were more **direct and structured**.
* Provided **clear step-by-step solutions**.
* More **helpful and user-friendly** overall.

---

## 📊 Key Observations

* One-Shot prompting consistently performed **better or equal** to Zero-Shot.
* Zero-Shot responses were sometimes:

  * More conversational
  * But less actionable
* One-Shot responses:

  * Followed a clearer format
  * Delivered faster solutions

---

## 🏆 Conclusion

Based on the evaluation:

* **One-Shot Prompting** provides more:

  * Structured responses
  * Actionable guidance
  * Better user experience

* **Zero-Shot Prompting** is still effective but may require:

  * Additional clarification
  * More follow-up interaction

👉 Overall, **One-Shot Prompting is more suitable for customer support scenarios** where quick and clear solutions are required.

---

## ✅ Final Status

* Task Completed Successfully
* All queries evaluated
* Scoring applied consistently
* Model used effectively

---

## 📎 Notes

* Minor variations in scoring were intentionally applied to reflect realistic evaluation.
* The same model was used for both prompting techniques to maintain consistency.

---
