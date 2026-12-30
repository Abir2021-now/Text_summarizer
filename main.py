import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
from docx import Document
from openai import OpenAI
import os
import threading
from dotenv import load_dotenv

#Load API Key
load_dotenv()

client = OpenAI(
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key=os.getenv("GEMINI_API_KEY"),
)

uploaded_content = ""
summary = ""

def upload_file():
    global uploaded_content
    file_path = filedialog.askopenfilename(
        title="Select Document",
        filetypes=[
            ("Supported Files", "*.txt *.docx"),
            ("Text Files", "*.txt"),
            ("Word Documents", "*.docx")
        ]
    )
    if not file_path:
        return

    try:
        extension = os.path.splitext(file_path)[1].lower()
        if extension == ".txt":
            with open(file_path, "r", encoding="utf-8") as file:
                uploaded_content = file.read()

        elif extension == ".docx":
            doc = Document(file_path)
            uploaded_content = "\n".join(
                paragraph.text for paragraph in doc.paragraphs
            )

        # Display uploaded content
        input_area.config(state=tk.NORMAL)
        input_area.delete("1.0", tk.END)
        input_area.insert(tk.END, uploaded_content)

        file_label.config(
            text="Uploaded: " + os.path.basename(file_path)
        )

        # Clear previous summary
        output_area.config(state=tk.NORMAL)
        output_area.delete("1.0", tk.END)
        output_area.config(state=tk.DISABLED)
        status_label.config(text="Document uploaded successfully!")
    except Exception as e:
        messagebox.showerror("Upload Error", str(e))


def summarize_text():
    global uploaded_content
    uploaded_content = input_area.get("1.0", tk.END).strip()

    if not uploaded_content:
        messagebox.showwarning(
            "Warning",
            "Please upload or enter some text first!"
        )
        return

    if not os.getenv("GEMINI_API_KEY"):
        messagebox.showerror(
            "API Key Missing",
            "Please set your GEMINI_API_KEY environment variable."
        )
        return
    summarize_button.config(state=tk.DISABLED)
    status_label.config(text="Generating summary... Please wait.")

    # Run API request in background
    threading.Thread(
        target=generate_summary,
        args=(uploaded_content,),
        daemon=True
    ).start()

def generate_summary(text):
    global summary
    try:
        prompt = f"""
        Summarize the following text into two concise bullet points:
        {text}
        """
        response = client.chat.completions.create(
            model="gemini-3.5-flash-lite",
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_completion_tokens=400
        )
        summary = response.choices[0].message.content or ""
        root.after(0, display_summary, summary)
    except Exception as e:
        root.after(0, show_error, str(e))

def display_summary(result):
    output_area.config(state=tk.NORMAL)
    output_area.delete("1.0", tk.END)
    output_area.insert(tk.END, result)
    output_area.config(state=tk.DISABLED)
    status_label.config(text="Summary generated successfully!")
    summarize_button.config(state=tk.NORMAL)

def show_error(error):
    summarize_button.config(state=tk.NORMAL)
    status_label.config(text="Summary generation failed.")
    messagebox.showerror("Summarization Error", error)

def clear_all():
    global uploaded_content, summary
    uploaded_content = ""
    summary = ""
    input_area.config(state=tk.NORMAL)
    input_area.delete("1.0", tk.END)

    output_area.config(state=tk.NORMAL)
    output_area.delete("1.0", tk.END)
    output_area.config(state=tk.DISABLED)

    file_label.config(text="No document uploaded")
    status_label.config(text="Ready to summarize")

root = tk.Tk()

root.title("AI Text Summarizer")
root.geometry("1000x750")
root.minsize(750, 600)
root.configure(bg="#F3F5F9")

# Styling
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "TButton",
    font=("Arial", 11, "bold"),
    padding=8
)

# Main heading
heading = tk.Label(
    root,
    text="AI TEXT SUMMARIZER",
    font=("Arial", 25, "bold"),
    bg="#F3F5F9",
    fg="#263B80"
)
heading.pack(pady=(20, 5))

subtitle = tk.Label(
    root,
    text="Upload your document and generate an AI-powered summary",
    font=("Arial", 11),
    bg="#F3F5F9",
    fg="#666666"
)
subtitle.pack(pady=(0, 15))

upload_frame = tk.Frame(
    root,
    bg="white",
    padx=15,
    pady=12
)
upload_frame.pack(fill=tk.X, padx=25, pady=8)

upload_button = tk.Button(
    upload_frame,
    text="📁 Upload Document",
    command=upload_file,
    font=("Arial", 11, "bold"),
    bg="#3157C8",
    fg="white",
    activebackground="#2445A5",
    padx=15,
    pady=8,
    relief=tk.FLAT,
    cursor="hand2"
)
upload_button.pack(side=tk.LEFT)

file_label = tk.Label(
    upload_frame,
    text="No document uploaded",
    font=("Arial", 10),
    bg="white",
    fg="#666666"
)
file_label.pack(side=tk.LEFT, padx=15)

input_title = tk.Label(
    root,
    text="DOCUMENT CONTENT",
    font=("Arial", 12, "bold"),
    bg="#F3F5F9",
    fg="#263B80"
)
input_title.pack(anchor="w", padx=30, pady=(12, 5))
input_area = scrolledtext.ScrolledText(
    root,
    height=10,
    font=("Arial", 11),
    wrap=tk.WORD,
    bg="white",
    fg="#333333",
    padx=12,
    pady=10,
    relief=tk.FLAT,
    bd=1
)
input_area.pack(
    fill=tk.BOTH,
    expand=True,
    padx=25,
    pady=5
)

button_frame = tk.Frame(
    root,
    bg="#F3F5F9"
)
button_frame.pack(pady=12)

summarize_button = tk.Button(
    button_frame,
    text=" Summarize Text ",
    command=summarize_text,
    font=("Arial", 12, "bold"),
    bg="#16865B",
    fg="white",
    padx=25,
    pady=10,
    relief=tk.FLAT,
    cursor="hand2"
)
summarize_button.pack(side=tk.LEFT, padx=10)

clear_button = tk.Button(
    button_frame,
    text="Clear All",
    command=clear_all,
    font=("Arial", 11, "bold"),
    bg="#D94A4A",
    fg="white",
    padx=20,
    pady=10,
    relief=tk.FLAT,
    cursor="hand2"
)
clear_button.pack(side=tk.LEFT, padx=10)

output_title = tk.Label(
    root,
    text="GENERATED SUMMARY",
    font=("Arial", 12, "bold"),
    bg="#F3F5F9",
    fg="#16865B"
)
output_title.pack(anchor="w", padx=30, pady=(8, 5))
output_area = scrolledtext.ScrolledText(
    root,
    height=9,
    font=("Arial", 11),
    wrap=tk.WORD,
    bg="white",
    fg="#222222",
    padx=12,
    pady=10,
    relief=tk.FLAT,
    bd=1,
    state=tk.DISABLED
)
output_area.pack(
    fill=tk.BOTH,
    expand=True,
    padx=25,
    pady=5
)

status_label = tk.Label(
    root,
    text="Ready to summarize",
    font=("Arial", 10),
    bg="#E2E8F5",
    fg="#263B80",
    anchor="w",
    padx=15,
    pady=8
)
status_label.pack(fill=tk.X, side=tk.BOTTOM, pady=(12, 0))

root.mainloop()
