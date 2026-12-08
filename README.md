
# 🖼️ Image Captioner

An AI-powered image captioning web application that automatically analyzes uploaded images and generates detailed, natural, and social-media-ready descriptions using the Groq API and Qwen Vision Model.

Upload an image, click a button, and get a polished caption within seconds!

## ✨ Features

- **AI-Powered Image Understanding:** Uses a vision-language model to analyze uploaded images.
- **Automatic Caption Generation:** Generates clear, natural, and meaningful image descriptions.
- **Social Media Ready:** Produces captions suitable for Instagram, Facebook, and other social media platforms.
- **Multiple Image Formats:** Supports JPG, JPEG, PNG, and WEBP.
- **Copy to Clipboard:** Easily copy generated captions with one click.
- **Simple User Interface:** Clean and interactive interface built with Streamlit.
- **Error Handling:** Handles missing API keys and API-related errors.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Groq API | AI model integration |
| Qwen Vision Model | Image understanding and caption generation |
| HTML & CSS | Custom UI styling |
| JavaScript | Copy-to-clipboard functionality |
| Python-dotenv | Environment variable management |
| Base64 | Image encoding |

## 🧠 AI Model

This project uses:

- **Model:** `qwen/qwen3.8-27b`
- **Provider:** Groq API

The model receives the uploaded image along with a carefully designed prompt and generates a single, clear, natural, and polished paragraph suitable for social media.

## 📂 Project Structure

```text
Image-Captioner/
│
├── app.py              # Main Streamlit application
├── .env                # API key configuration
├── .gitignore          # Files excluded from Git
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Image-Captioner.git
```

### 2. Navigate to the Project Directory

```bash
cd Image-Captioner
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

If you don't have a `requirements.txt` file, create one with:

```text
streamlit
python-dotenv
groq
```

Then run:

```bash
pip install -r requirements.txt
```

### 5. Configure the API Key

Create a `.env` file in the root directory and add your Groq API key:

```env
GROQ_API=your_groq_api_key
```

Get your API key from:

https://console.groq.com/keys

**Note:** Never share your API key or upload your `.env` file to GitHub.

### 6. Run the Application

Execute the following command:

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 🚀 How to Use

1. Open the Image Captioner web application.
2. Click **Upload your image**.
3. Select an image in JPG, JPEG, PNG, or WEBP format.
4. Preview the uploaded image.
5. Click **Generate Description**.
6. Wait for the AI model to analyze the image.
7. View the generated caption.
8. Click **Copy to clipboard** to copy the description.

## 🔄 How It Works

```text
Upload Image
     |
     v
Display Image Preview
     |
     v
Convert Image to Base64
     |
     v
Send Image + Prompt to Groq API
     |
     v
Qwen Vision Model Analyzes Image
     |
     v
Generate Natural Language Caption
     |
     v
Display Generated Description
     |
     v
Copy Caption to Clipboard
```

## 🔐 Environment Variables

The application requires the following environment variable:

| Variable | Description |
|---|---|
| `GROQ_API` | Your Groq API key |

Make sure the `.env` file is included in your `.gitignore`:

```gitignore
.env
venv/
__pycache__/
*.pyc
```

## 🔮 Future Enhancements

Some planned improvements include:

- Multiple caption styles (Creative, Professional, Funny, Aesthetic).
- Automatic hashtag generation.
- Multilingual caption generation.
- Platform-specific captions for Instagram, Facebook, and LinkedIn.
- Image analysis with object and scene recognition.
- Caption history and download functionality.
- Batch image caption generation.

## 🤝 Contributing

Contributions are welcome!

If you have ideas for improvements or want to add new features:

1. Fork this repository.
2. Create a new branch.
3. Make your changes.
4. Commit your changes.
5. Submit a Pull Request.

## 👨‍💻 Author

*Madhumitha R*

GitHub: https://github.com/madhumitha-r26

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).


## 📷 Screenshot
![alt text](<Screenshot.png>)

## Demo Video

[https://youtu.be/NqASoCgI8hI?si=xAaeh9e-U0-bS6d8](https://youtu.be/NqASoCgI8hI?si=xAaeh9e-U0-bS6d8)


---

⭐ If you find this project useful, consider giving it a star!

