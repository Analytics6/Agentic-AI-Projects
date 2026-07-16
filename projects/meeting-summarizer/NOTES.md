# Project 4 Walkthrough: AI Meeting Summarizer and Action-Item Generator

## 1. Purpose

This system converts meeting audio and video into structured transcripts, summaries, decisions, and automated action items.

## 2. Architecture

- upload recorded media
- extract audio from video
- transcribe speech into text using Azure Speech or Whisper
- perform speaker diarization and transcript cleanup
- summarize by LLM
- identify decisions, risks, deadlines, and action items
- assign owners and send summaries to collaboration tools
- store transcripts in a searchable history store

## 3. Technology Choice

LlamaIndex is used for ingesting transcript artifacts, building retrieval structures, and generating grounded meeting summaries.

## 4. Production Design

Use Azure Speech for speech-to-text, Blob Storage for media, and a search/indexing backend for repeated retrieval. Integrate with Outlook or Teams for proactive sharing.

## 5. Azure DevOps Deployment Approach

Recommended CI/CD:

1. package the media ingestion service
2. validate transcript and summary APIs
3. deploy to Azure Container Apps
4. attach monitoring and alerting for file processing failures

## 6. Key Extensions

- speaker-aware summaries
- follow-up reminders
- searchable archive of all meetings
- policy-redaction for sensitive meetings
