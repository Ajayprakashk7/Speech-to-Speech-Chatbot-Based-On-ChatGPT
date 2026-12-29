# 🎙️ Voice AI Assistant

> Experimental speech-to-speech chatbot combining speech recognition, an LLM, text-to-speech, and voice-controlled automation.

## Overview

This project is an early AI/voice-assistant prototype built around conversational interaction. A user speaks into the application, the system processes the request through an LLM, and the response is returned as speech.

It also explores voice commands for smart-home style automation.

## Architecture

```text
Microphone
    ↓
Speech Recognition
    ↓
Natural-language Request
    ↓
LLM
    ↓
Response
    ↓
Text-to-Speech
    ↓
Audio Output
```

## Features

- Speech input through a microphone.
- Conversational LLM responses.
- Text-to-speech output.
- Experimental smart-home command handling.
- Flask-based application components.

## Tech Stack

- Python
- Flask
- OpenAI API
- SpeechRecognition
- PyAudio
- Requests

## Getting Started

### Prerequisites

- Python 3.x
- OpenAI API access
- Working microphone and audio output

### Install

```bash
git clone https://github.com/Ajayprakashk7/Speech-to-Speech-Chatbot-Based-On-ChatGPT.git
cd Speech-to-Speech-Chatbot-Based-On-ChatGPT

pip install -r requirements.txt
```

Set your API credentials through environment variables. **Do not commit API keys to the repository.**

### Run

```bash
python ProjectAi.py
```

## Project Status

**Experimental / legacy prototype.**

The project demonstrates an early voice-AI architecture and is not intended to represent a production-grade assistant.

## What I Would Improve

- Streaming speech recognition and audio generation.
- Async request handling.
- Tool/function calling for automation.
- Conversation memory.
- Provider abstraction.
- Authentication and access control.
- Automated tests.
- Secure configuration management.

## Author

**Ajay Prakash** · [Portfolio](https://ajayprakash.dev) · [GitHub](https://github.com/Ajayprakashk7)

Use the OpenAI Python SDK with the Responses API. Set OPENAI_API_KEY and OPENAI_MODEL locally. Running the assistant contacts external providers and may incur usage charges. The tests mock the providers.
