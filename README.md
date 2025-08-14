# AI Blog Generator

A simple web application that generates informative content on any topic using Google's Gemini AI.

## 🎥 Demo Video

Watch the application in action: [Demo Video](https://drive.google.com/file/d/1d2odUCycf1PkylmH9QSeWSXBoltTTg_X/view?usp=drive_link)

## Features

- Clean, responsive web interface
- Flask backend for secure API handling
- Google Gemini AI integration
- Plain text output (no HTML formatting)
- Real-time content generation

## Setup

1. Install required Python packages:
   ```bash
   pip install Flask requests Flask-Cors
   ```

2. Set up your Google Gemini API key:
   - Get an API key from Google AI Studio
   - Replace the API key in `backend/app.py`

3. Run the application:
   ```bash
   python backend/app.py
   ```

4. Open your browser and go to `http://127.0.0.1:5000`

## Project Structure

```
aiBlog/
├── backend/
│   └── app.py          # Flask server and API integration
├── index.html          # Frontend interface
└── README.md          # Project documentation
```

## Usage

1. Enter any topic in the input field
2. Click "Generate" or press Enter
3. The AI will provide detailed information about the topic
4. Output is displayed as clean, readable text

## Technologies Used

- **Backend**: Python, Flask, Google Gemini API
- **Frontend**: HTML, CSS, JavaScript, TailwindCSS
- **AI Model**: Google Gemini 2.0 Flash

## License

This project is open source and available under the MIT License.
