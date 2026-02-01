# Voice Translation Agent (English ↔ Hindi ↔ Punjabi)

A robust voice-to-voice translation web app built with **Flask**, **Web Speech API**, and **Hugging Face Transformers**.

It supports bi-directional translation between **English**, **Hindi**, and **Punjabi**, with features like Pivot Translation for accuracy and Text-to-Speech (TTS) for output.

## 🚀 Features

*   **Real-time Speech Input**: Uses the browser's Web Speech API for low-latency speech-to-text.
*   **Multi-Model Architecture**: 
    *   **English ↔ Hindi**: Powered by lightweight `Helsinki-NLP/opus-mt` models.
    *   **English ↔ Punjabi**: Powered by `facebook/nllb-200-distilled-600M` for high accuracy.
*   **Pivot Translation**: 
    *   Hindi ↔ Punjabi pairs are automatically routed through English (e.g., Hindi → English → Punjabi) to avoid low-quality direct translations.
*   **Text Normalization**: Automatic cleanup of Punjabi script (Gurmukhi) to handle unicode variations.
*   **Text-to-Speech (TTS)**: Reads the translated output aloud.
*   **Responsive UI**: Clean, modern interface using CSS variables and Flexbox.

## 🛠️ Tech Stack

*   **Frontend**: HTML5, CSS3, JavaScript (Web Speech API, SpeechSynthesis API)
*   **Backend**: Python, Flask, Flask-CORS
*   **AI Models**: 
    *   `Helsinki-NLP/opus-mt-en-hi`
    *   `Helsinki-NLP/opus-mt-hi-en`
    *   `facebook/nllb-200-distilled-600M` (NLLB)

## 📦 Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/Hey-Ritik/en-hi-pa-voice-translation.git
    cd en-hi-pa-voice-translation
    ```

2.  **Create a virtual environment** (optional but recommended):
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## 🏃‍♂️ Usage

1.  **Start the server**:
    ```bash
    python run.py
    ```
    *Note: The first run will download model files (~3GB total). Please be patient.*

2.  **Open the app**:
    Navigate to [http://localhost:5000](http://localhost:5000) in your browser.

3.  **Translate**:
    *   Select your source and target languages.
    *   Click **Start Listening** and speak.
    *   The app will transcribe your speech, translate it, and speak it back.

## ⚠️ Limitations

*   **Browser Support**: The Web Speech API works best in **Google Chrome**, **Edge**, and **Brave**. Firefox support is limited.
*   **Initial Load**: The first translation request might take a few seconds as models load into memory.
*   **Memory Usage**: Requires ~4GB of free RAM to hold the models.

## 🤝 License

Free to use for educational and prototype purposes.
