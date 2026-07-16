# Project 3 Walkthrough: Generative AI Customer Support Chatbot

## 1. Purpose

This project creates an intelligent support assistant that answers customer questions, handles sentiment and intent, and escalates unresolved problems to human teams.

## 2. Architecture

- knowledge ingestion from FAQs, product guides, and past conversations
- cleaning and normalization
- vector retrieval over the support corpus
- intent and sentiment classification
- response generation from LLM context
- ticket creation and escalation logic
- conversation memory and feedback loop

## 3. Technology Choice

The OpenAI Agents SDK coordinates specialized agents for:

- intent classification
- knowledge lookup
- troubleshooting
- ticket creation
- escalation routing

## 4. Production Design

Store knowledge in a vector database and connect support workflows to ticketing systems such as Jira, Zendesk, or ServiceNow. Use channel adapters for website chat, Teams, or WhatsApp.

## 5. Azure DevOps Deployment Approach

Pipeline stages should include:

1. dependency and lint validation
2. integration test for chat and ticket flows
3. Docker image build
4. deployment to Azure-hosted site with monitoring

## 6. Key Extensions

- human-agent handoff
- sentiment-triggered escalation
- conversation history retention
- SLA-aware ticket routing
