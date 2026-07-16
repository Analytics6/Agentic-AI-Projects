# Project 2 Walkthrough: AI Resume and Job-Matching Assistant

## 1. Purpose

This solution analyzes resume content, compares it against job descriptions, and recommends improvements for better career alignment.

## 2. Architecture

- Resume intake API
- extraction of experience, skills, education, and projects
- vectorization of resumes and jobs
- semantic matching engine
- gap identification and resume feedback
- cover-letter generation
- application tracking store

## 3. Technology Choice

CrewAI is used to coordinate specialist agents such as:

- Skills extraction agent
- Matching agent
- Gap analysis agent
- Resume optimization agent
- Cover letter agent

## 4. Production Design

Persist candidate profiles and tracked applications in a database such as PostgreSQL. Add identity-based authentication for recruiters and candidates, and expose role-specific dashboards.

## 5. Azure DevOps Deployment Approach

Use Azure Pipelines to:

1. install dependencies
2. run API and agent smoke tests
3. package the app in Docker
4. deploy to Azure Web App or Azure Container Apps

## 6. Key Extensions

- export PDFs and job portals integration
- application status tracking
- ATS-friendly resume scoring
- interview readiness recommendations
