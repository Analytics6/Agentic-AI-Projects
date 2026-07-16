# 2. AI Resume and Job-Matching Assistant

## Objective

Analyse resumes, match candidates to job descriptions, and recommend role-specific improvements.

## End-to-End Workflow

1. Upload resume PDFs and job descriptions.
2. Extract structured profile data.
3. Generate embeddings for both resumes and jobs.
4. Compute semantic similarity scores.
5. Highlight missing skills and gaps.
6. Generate customised resume improvement suggestions.
7. Produce cover letters for shortlisted roles.
8. Track job applications and interview status.
9. Store application state in a database.
10. Deploy with authentication and monitoring.

## Framework Assignment

This project uses CrewAI as the multi-agent orchestration layer for candidate analysis, matching, and recommendation workflows.

## Project Notes

The starter exposes API endpoints for a resume intake flow and a job-matching workflow. It is designed to be upgraded with a relational database, SSO, and Azure App Service hosting.
