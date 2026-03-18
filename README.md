# Text Summarizer using Claude API

A simple Python app that takes text input from the user and summarizes it using the Anthropic Claude API.

## Requirements

- Python 3.8+
- An [Anthropic API key](https://console.anthropic.com/)

## Setup

1. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

2. **Set your API key:**

   ```bash
   export ANTHROPIC_API_KEY="your-api-key-here"
   ```

   On Windows:

   ```cmd
   set ANTHROPIC_API_KEY=your-api-key-here
   ```

## Usage

Run the script:

```bash
python main.py
```

Paste your text, then type `END` on a new line to submit:

```
=== Text Summarizer using Claude API ===
Paste your text below. When done, enter a blank line followed by END:

The Amazon rainforest is the world's largest tropical rainforest...
END

Summarizing...

=== Summary ===
The Amazon rainforest is the largest tropical rainforest on Earth...
```

## How It Works

1. The user pastes any amount of text
2. The text is sent to Claude (`claude-opus-4-6`) via the Anthropic API
3. Claude returns a concise summary which is printed to the terminal
