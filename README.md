# LLM-ChatBot

A simple yet powerful Question & Answer chatbot built with **LangChain** and **Streamlit**, powered by **Groq's LLM models**.

## 📋 Overview

This project provides an interactive web interface where users can ask questions and receive intelligent responses from various Large Language Models (LLMs). The application uses LangChain for orchestrating the LLM pipeline and Streamlit for the user interface.

## ✨ Features

- **Multiple LLM Support**: Choose from different LLM models including:
  - `llama-3.1-8b-instant`
  - `openai/gpt-oss-20b`
  - `qwen/qwen3-32b`
- **Simple & Intuitive UI**: Clean Streamlit interface for easy interaction
- **LangChain Integration**: Utilizes LangChain's powerful chaining capabilities
- **Environment Variable Management**: Secure API key handling with `.env` file

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Groq API Key ([Get one here](https://console.groq.com))

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd LLM-ChatBot
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**
   
   Create a `.env` file in the root directory and add your Groq API key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

## 🎯 Usage

1. **Run the application**
   ```bash
   streamlit run chatbot_app.py
   ```

2. **Interact with the chatbot**
   - Select your preferred LLM model from the dropdown
   - Enter your question in the text input field
   - Click "Get Response" to receive an answer

## 📁 Project Structure

```
LLM-ChatBot/
├── .gitignore                   # Ignore rules for Git (exclude files/folders from version control)
├── .python-version              # Python version specification
├── chatbot_app.py               # Main application file
├── LICENSE                      # Project MIT license
├── LLM_Bot_Experiments.ipynb    # Experimental notebook
├── pyproject.toml               # Project configuration
├── README.md                    # Project documentation
├── requirements.txt             # Python dependencies
└── uv.lock                      # UV package manager lock file
```

## 🛠️ Technologies Used

- **[LangChain](https://python.langchain.com/)**: Framework for building LLM applications
- **[Streamlit](https://streamlit.io/)**: Web application framework
- **[Groq](https://groq.com/)**: Fast LLM inference platform
- **[Python-dotenv](https://pypi.org/project/python-dotenv/)**: Environment variable management

## 📝 How It Works

1. **Prompt Template**: Defines a system message and user input structure
2. **LLM Model**: Connects to Groq's API with the selected model
3. **Output Parser**: Converts LLM response to string format
4. **Chain**: Links prompt → model → parser for streamlined execution

## 🔧 Configuration

The chatbot uses a simple system prompt:
```
"You are a helpful assistant, answer questions to user queries"
```

You can modify this in `chatbot_app.py` to customize the chatbot's behavior.

## 📦 Dependencies

Key dependencies include:
- `streamlit`
- `langchain-core`
- `langchain-groq`
- `python-dotenv`

See `requirements.txt` for the complete list.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👤 Author

**Sunil**  
Email: amgothsunil422@gmail.com

## 🙏 Acknowledgments

- [LangChain](https://www.langchain.com/) for the LLM framework
- [Groq](https://groq.com/) for fast LLM inference
- [Streamlit](https://streamlit.io/) for the amazing web framework

---

**Note**: Make sure to keep your `.env` file secure and never commit it to version control. The `.gitignore` file should include `.env` to prevent accidental exposure of API keys.