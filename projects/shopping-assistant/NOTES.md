# Project 5 Walkthrough: AI-Powered Product Recommendation and Shopping Assistant

## 1. Purpose

This project helps shoppers discover, compare, and choose products through natural-language interactions and context-aware recommendation logic.

## 2. Architecture

- catalogue ingestion and normalization
- products embedded and stored in a vector database
- semantic retrieval by preference and purchase intent
- recommendation layer
- product comparison engine
- inventory and order-tracking connections
- personalised shopping support

## 3. Technology Choice

Semantic Kernel coordinates retrieval, planning, and recommendation workflows using a plugin-based architecture.

## 4. Production Design

Integrate with product APIs, inventory systems, cart APIs, and payment flows. For customer-facing deployment, add preferences, profile awareness, and secure checkout controls.

## 5. Azure DevOps Deployment Approach

Recommended Azure DevOps workflow:

1. package the API and UI
2. run functional recommendation tests
3. publish Docker image
4. deploy to Azure for website or mobile back-end service

## 6. Key Extensions

- personalised rankers
- seasonal promotion support
- cart and wishlist memory
- inventory-aware recommendation fallback
