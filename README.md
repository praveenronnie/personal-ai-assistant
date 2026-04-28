# AI Knowledge Assistant (RAG with Ollama + FAISS) -> Version-1

A local AI assistant that lets you upload PDFs and ask questions about them.  
It uses embeddings + vector search to find relevant parts of the document and then generates answers using a local LLM.

---

## Features

- Upload PDF documents
- Extract and chunk text automatically
- Store embeddings in FAISS vector database
- Semantic search over document content
- Chat-style interface using Streamlit
- Local inference using Ollama (no cloud needed)

---

## Tech Stack

- Streamlit – UI
- FAISS – Vector database
- Ollama – Embeddings + LLM
- PyMuPDF (fitz) – PDF text extraction
- spaCy – Sentence splitting

---

## How It Works

1. PDF is uploaded
2. Text is extracted from the file
3. Text is split into chunks
4. Each chunk is converted into embeddings (nomic-embed-text via Ollama)
5. Embeddings are stored in FAISS index
6. User asks a question
7. Question is embedded and matched against stored chunks
8. Top relevant chunks are sent to the LLM
9. LLM generates final answer


## 🖼️ Output Preview

### 📌 Document Overview
![Document Overview](images/doc_overview.png)

### 💬 Query 1 Result
**Query:** Tell me about this document?

![Query 1](images/output-1.png)

---

### 💬 Query 2 Result
**Query:** Give me candidate details?

![Query 2](images/output-2.png)

---

### 💬 Query 3 Result
**Query:** Give me candidate's technical skills

![Query 3](images/output-3.png)

---

## Response generated

Test document -> Curriculum Vitae

query 1 => Tell me about this document?

Response Generated:
'''This document appears to be a resume or CV of an experienced software developer with a strong background in Java and a wide range of technical skills. The individual has worked on several projects, including a cloud-native expense management system, and has demonstrated expertise in areas such as backend system design, performance optimization, and DevOps.

The document provides a clear overview of the individual's professional experience, highlighting their achievements, responsibilities, and skills. It also includes additional information about their interests and availability for remote work opportunities.

Overall, this document presents a thorough and well-structured summary of the candidate's qualifications and experience, making it suitable for use in job applications or other professional contexts.
'''

Query-2 => Give me candidate details?

Generated Response:

Here are the details about Praveen M:

Name: Praveen M Contact Information: praveenmani35@gmail.com, (+91) 73396 15266 LinkedIn Profile: linkedin.com/in/praveenm2000

Summary of Qualifications: Praveen has a background in software engineering with hands-on experience in building scalable applications. He is skilled in designing and optimizing high-performance APIs, implementing data ingestion pipelines, and managing development lifecycles.

Professional Experience: Praveen worked as a Software Developer at Quinbay Technologies from March 2022 to April 2023, where he learned Java from scratch and independently resolved complex tickets. He co-owned backend responsibilities in a lean team and managed feature development, bug fixes, production deployments, and cross-functional coordination with product, frontend, and DevOps teams.

Technical Skills: Praveen has expertise in programming languages like Java, SQL, JavaScript, HTML5, and CSS3. He is also skilled in frameworks such as Spring Boot and VueJS, architecture patterns including microservices and event-driven architecture, and data storage systems like PostgreSQL, MySQL, and Redis.

Personal Details: Praveen is available for relocation and open to remote work opportunities. He is passionate about backend system design, AI integration, and performance optimization.

Query-3 => Give me candidate's technical skills

Generated Response:

" Based on the provided information, Praveen M has a solid foundation in various technical skills. He is proficient in multiple programming languages, including Java, SQL, JavaScript, HTML5, and CSS3.

In terms of frameworks and libraries, Praveen has hands-on experience with Spring Boot, Spring Framework, Spring Security, Apache Camel, and VueJS. He also has knowledge of RESTful API Design, Microservices Architecture, Event-Driven Architecture, and Message Queues (RabbitMQ and Kafka).

Praveen's expertise extends to database management systems such as PostgreSQL, MySQL, Microsoft SQL Server, and Redis for caching and session storage. Additionally, he is well-versed in performance optimization techniques like Caching Strategies using Redis, Load Balancing, and Asynchronous Processing.

For development and deployment purposes, Praveen has experience with Git, Maven, Jenkins, Docker (basic), IntelliJ IDEA, Postman, and Visual Studio. He also has a good understanding of OpenTelemetry for monitoring and observability.

In the realm of testing, Praveen is familiar with JUnit and uses Postman for API testing. Overall, he has a robust set of technical skills that demonstrate his ability to design, develop, and optimize scalable software applications.

---
