# 3. Generative AI Customer Support Chatbot

## Objective

Create an AI-first support agent that answers customer questions, preserves context, and opens tickets when resolution cannot be completed automatically.

## End-to-End Workflow

1. Ingest support knowledge base content.
2. Build a vector store using ChromaDB.
3. Classify customer intent and sentiment.
4. Retrieve support context as needed.
5. Generate a grounded support response.
6. Keep conversation state.
7. Escalate unresolved issues.
8. Create support tickets and assign priority.
9. Capture feedback for future training.
10. Deploy via a website, Teams, or Slack.

## Framework Assignment

This project uses the OpenAI Agents SDK for intent-aware orchestration and conversational automation.

## Project Notes

The starter keeps the architecture clean: a knowledge layer, a ticketing layer, and an analytics layer. It can be extended with Azure Communication Services or Microsoft Teams channels.
