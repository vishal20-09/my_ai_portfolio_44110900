# Untitled

# AI-Powered FAQ Assistant

## 1. Title of the Project

**AI-Powered FAQ Assistant from a Fixed Knowledge Base**

## 2. Problem Statement

Students frequently need information about academic activities, hostel facilities, examinations, attendance, scholarships and other university-related services.

Finding this information manually can be time-consuming, especially when students need to search through multiple sources or contact university departments for common queries.

The objective of this project is to develop an AI-powered FAQ Assistant that allows students to ask questions through a simple chat interface and receive relevant answers from a predefined FAQ knowledge base.

The application uses similarity-based FAQ retrieval and an AI language model to generate clear, conversational responses. It also handles questions when the required information is unavailable in the knowledge base.

## 3. Working Flow and Prompts

### 3.1 Working Flow

The application follows these steps:

1. The user opens the FAQ Assistant web application.
2. The user enters a question through the Streamlit chat interface.
3. The application receives the question using Python.
4. The system searches the FAQ CSV dataset for relevant questions.
5. It calculates text similarity using Python's SequenceMatcher.
6. The top five matching FAQ records are selected.
7. Relevant FAQ information is prepared as context.
8. The question and retrieved context are sent to the Groq API.
9. The AI model generates a natural-language response.
10. Streamlit displays the response to the user.

### 3.2 Technologies Used and Why

**1. Python – Backend Programming**

Python handles the application's main logic, dataset processing, FAQ retrieval and API communication.

Why Python?

- Simple and readable programming language.
- Supports API integration.
- Provides libraries for data processing.
- Makes application development easier.

**2. Streamlit – Frontend Development**

Streamlit is used to create the web interface.

Why Streamlit?

- Builds interactive web applications using Python.
- Provides chat input, sidebar and message components.
- Reduces the need for separate HTML, CSS and JavaScript development.
- Supports easy deployment.

**3. Pandas – Dataset Processing**

Pandas is used to load and process the FAQ CSV file.

Why Pandas?

- Reads CSV files using `pd.read_csv()`.
- Organises information into DataFrames.
- Makes accessing FAQ questions and answers easier.

**4. Groq API – AI Integration**

Groq API connects the application to an AI language model.

Why an API?

- Connects the Python application to an externally hosted AI model.
- Processes the user's question along with retrieved FAQ information.
- Generates natural-language answers.
- Avoids the need to host an AI model locally.

**Model Used:** openai/gpt-oss-20b

**5. SequenceMatcher – Similarity Matching**

SequenceMatcher from Python's difflib library compares the user's question with the questions in the FAQ dataset.

It calculates similarity scores, ranks the matching FAQs and selects the top five results.

**6. Pathlib – File Management**

Pathlib is used to construct the dataset path relative to the application file, helping the application locate the CSV file during local execution and cloud deployment.

**7. Session State – Conversation Management**

Streamlit session state maintains the conversation history so previous messages remain visible during the session.

### 3.3 Prompt Engineering

Prompt engineering provides instructions to the AI model about how to answer student questions.

The system prompt defines the assistant's role and instructs it to:

- Act as a helpful student FAQ assistant.
- Use the supplied FAQ knowledge base.
- Avoid inventing university-related information.
- Provide clear and understandable answers.
- Indicate when the requested information is unavailable.

The user prompt contains the retrieved FAQ context and the student's question.

This helps the AI model generate responses based on the available knowledge rather than relying entirely on general information.

**Model Configuration:** Temperature is set to 0.2 to encourage focused and consistent responses.

## 4. Input and Dataset

### 4.1 Input

The main input is a natural-language question entered by the student through the Streamlit chat interface.

Example questions:

- How can I obtain the fee structure for a course?
- What hostel facilities are available?
- How can I find examination information?
- What are the available student services?

### 4.2 Dataset Description

The project uses a predefined CSV dataset named `faq.csv`.

The dataset contains **51 FAQ records** and five columns.

| Column | Description |
| --- | --- |
| faq_id | Unique FAQ identification number |
| category | Category of the FAQ |
| question | Frequently asked question |
| answer | Corresponding answer |
| last_updated | Last updated date |

**Dataset Location:** `data/faq.csv`

The CSV dataset acts as the fixed knowledge base for retrieving relevant information and generating answers.

## 5. Screenshots of Outputs

### 5.1 FAQ Assistant Homepage

![image.png](image.png)

The homepage displays the application title, description, FAQ information and chat interface.

### 5.2 Student Question and AI-Generated Answer

![image.png](image%201.png)

This screenshot demonstrates how the application receives a student's question and generates an answer using the retrieved FAQ information and Groq AI model.

## 6. Future Enhancements

1. **Improved FAQ Retrieval:** Implement vector search and embeddings for better semantic matching.
2. **Multilingual Support:** Allow students to ask questions in multiple languages.
3. **Larger Knowledge Base:** Add more FAQs covering additional university departments and services.
4. **Admin Dashboard:** Allow authorised administrators to add, edit and delete FAQ records.
5. **Conversation History:** Provide an option to save and review previous conversations.
6. **Feedback System:** Allow students to rate answers and report incorrect information.
7. **Analytics Dashboard:** Identify frequently asked questions and unanswered queries.
8. **Source References:** Display the FAQ reference used to generate each response.

## 7. Final Conclusion

The AI-Powered FAQ Assistant demonstrates the integration of Python, Streamlit, Pandas, similarity-based retrieval and the Groq API to develop an interactive question-answering application.

The application allows students to enter questions in natural language, retrieves relevant information from a predefined FAQ dataset and generates conversational responses using an AI language model.

The project provides a simple and accessible approach to finding common student-related information while demonstrating practical applications of API integration, prompt engineering, data processing and AI-powered application development.

The application is deployed using Streamlit Community Cloud, making it accessible through a web browser.