const sourceLangSelect = document.getElementById('source-lang');
const targetLangSelect = document.getElementById('target-lang');
const toggleBtn = document.getElementById('toggle-btn');
const btnText = document.getElementById('btn-text');
const statusText = document.getElementById('status-text');
const transcriptP = document.getElementById('transcript');
const translationP = document.getElementById('translation');

let recognition;
let isListening = false;
let finalTranscript = '';

// Check browser support
if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    recognition = new SpeechRecognition();
    recognition.continuous = true;
    recognition.interimResults = true;
} else {
    alert("Web Speech API is not supported in this browser. Please use Chrome or Edge.");
}

function updateLang() {
    // Map internal codes 'en', 'hi', 'pa' to Web Speech API codes
    const speechLangMap = {
        'en': 'en-US',
        'hi': 'hi-IN',
        'pa': 'pa-IN' // Punjabi (India)
    };
    if (recognition) {
        recognition.lang = speechLangMap[sourceLangSelect.value];
    }
}

// Initial setup
updateLang();
sourceLangSelect.addEventListener('change', () => {
    updateLang();
    if (isListening) {
        // Restart to apply language change
        stopListening();
        startListening();
    }
});

toggleBtn.addEventListener('click', () => {
    if (isListening) {
        stopListening();
    } else {
        startListening();
    }
});

function startListening() {
    if (!recognition) return;

    try {
        recognition.start();
        isListening = true;
        updateUIState(true);
        finalTranscript = '';
        transcriptP.textContent = '';
        transcriptP.classList.remove('placeholder');
        translationP.textContent = ' listening...';
        translationP.classList.add('placeholder');
    } catch (e) {
        console.error("Start error:", e);
    }
}

function stopListening() {
    if (!recognition) return;
    recognition.stop();
    isListening = false;
    updateUIState(false);
}

function updateUIState(listening) {
    if (listening) {
        toggleBtn.classList.add('listening');
        toggleBtn.classList.remove('start');
        btnText.textContent = 'Stop Listening';
        statusText.textContent = 'Listening...';
        statusText.style.color = '#ef4444';
    } else {
        toggleBtn.classList.remove('listening');
        toggleBtn.classList.add('start');
        btnText.textContent = 'Start Listening';
        statusText.textContent = 'Ready';
        statusText.style.color = '#64748b';
    }
}

if (recognition) {
    recognition.onstart = () => {
        statusText.textContent = 'Microphone Active...';
        statusText.style.color = '#10b981'; // Green
    };

    recognition.onaudiostart = () => {
        statusText.textContent = 'Detecting Audio...';
    };

    recognition.onresult = async (event) => {
        let interimTranscript = '';
        let isFinalChunk = false;

        for (let i = event.resultIndex; i < event.results.length; ++i) {
            if (event.results[i].isFinal) {
                finalTranscript = event.results[i][0].transcript;
                isFinalChunk = true;
            } else {
                interimTranscript += event.results[i][0].transcript;
            }
        }

        transcriptP.textContent = finalTranscript + (interimTranscript ? ' ' + interimTranscript : '');
        transcriptP.classList.remove('placeholder');

        if (isFinalChunk && finalTranscript.trim().length > 0) {
            await translateText(finalTranscript);
        }
    };

    recognition.onerror = (event) => {
        console.error("Speech error", event.error);
        statusText.textContent = `Error: ${event.error}`;
        statusText.style.color = '#ef4444';

        if (event.error === 'not-allowed') {
            alert("Microphone access blocked. Please allow microphone permission in your browser settings (look for the camera/mic icon in the address bar).");
        } else if (event.error === 'no-speech') {
            statusText.textContent = 'No speech detected. Try again.';
        } else if (event.error === 'network') {
            alert("Network error with Speech API. Please check your connection.");
        } else {
            alert(`Speech Recognition Error: ${event.error}`);
        }
        stopListening();
    };

    recognition.onend = () => {
        if (isListening) {
            stopListening();
        }
    };
}

const speakBtn = document.getElementById('speak-btn');

async function translateText(text) {
    translationP.classList.remove('placeholder');
    translationP.textContent = "Translating...";

    const sourceLang = sourceLangSelect.value;
    const targetLang = targetLangSelect.value;

    try {
        const response = await fetch('http://localhost:5000/translate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                text: text,
                source_lang: sourceLang,
                target_lang: targetLang
            })
        });

        const data = await response.json();

        if (data.translated_text) {
            translationP.textContent = data.translated_text;
            speakText(data.translated_text, targetLang);
        } else {
            translationP.textContent = "Translation error.";
        }
    } catch (e) {
        console.error("Translation api error", e);
        translationP.textContent = "Network error.";
    }
}

// Speak Button
if (speakBtn) {
    speakBtn.addEventListener('click', () => {
        const text = translationP.textContent;
        if (text && !translationP.classList.contains('placeholder')) {
            speakText(text, targetLangSelect.value);
        }
    });
}

function speakText(text, lang) {
    if (!window.speechSynthesis) return;

    // Stop any current speech
    window.speechSynthesis.cancel();

    const utterance = new SpeechSynthesisUtterance(text);

    // Map our codes to browser locale
    const langMap = {
        'en': 'en-US',
        'hi': 'hi-IN',
        'pa': 'pa-IN'
    };

    utterance.lang = langMap[lang] || 'en-US';
    window.speechSynthesis.speak(utterance);
}
