# AI Text Summarizer

A desktop text summarization application built with Python and Tkinter. It uses Google's Gemini API to turn pasted text or uploaded documents into a concise two-bullet-point summary.

## Features

- Upload text (`.txt`) or Word (`.docx`) documents
- Paste or edit document content directly in the app
- Generate concise AI-powered summaries
- Clear the input and output areas with one click
- Run summarization in a background thread without freezing the interface

## Requirements

- Python 3.9 or newer
- A Google Gemini API key

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Abir2021-now/Text_summarizer.git
   cd Text_summarizer
   ```

2. Install the required Python packages:

   ```bash
   pip install python-docx openai python-dotenv
   ```

3. Create a `.env` file in the project directory:

   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

   Replace `your_api_key_here` with a valid Gemini API key.

## Usage

Start the application:

```bash
python main.py
```

1. Upload a `.txt` or `.docx` file, or paste text into the document content area.
2. Click **Summarize Text**.
3. Read the generated summary in the **Generated Summary** section.
4. Use **Clear All** to reset the input and output areas.

## How It Works

The application reads local text or Word documents, sends the content to Google's Gemini API through the OpenAI-compatible client interface, and displays the returned summary in the Tkinter interface.

## Project Structure

```text
Text_summarizer/
├── main.py       # Tkinter interface and summarization logic
└── README.md     # Project documentation
```

## Notes

- The `GEMINI_API_KEY` environment variable is required before summarization.
- Text is summarized into two concise bullet points.
- Uploaded document content can be edited before generating the summary.
