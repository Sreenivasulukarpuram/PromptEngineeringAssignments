# Prompt Engineering with Gemini API

## Overview
This project demonstrates different prompt engineering techniques using Google's Gemini API.

## Techniques Covered
- Zero-shot prompting
- One-shot prompting
- Few-shot prompting
- Multi-shot prompting
- Chain-of-Thought (CoT)
- Zero-shot CoT

## Setup

### 1. Clone Repo
git clone <repo_url>
cd prompt-engineering

### 2. Create Virtual Environment (Windows)
python -m venv venv
venv\Scripts\activate

### 3. Install Dependencies
pip install -r requirements.txt

### 4. Add API Key
Create `.env` file:
Add your API Key here

### 5. Run Project
python src/main.py

## Output
Each prompt strategy will generate responses demonstrating different reasoning capabilities.

## Security
- Never commit `.env` file
- Use environment variables for API keys

## Learning Outcome
Understand how prompt design impacts model outputs.