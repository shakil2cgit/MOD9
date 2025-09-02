# Virtual Try-On Application

This project is a Virtual Try-On system that allows users to upload images, select regions for clothing application, input prompts for clothing styles, and view the final try-on results along with the mask images used during the inpainting process.

## Features

- **Image Upload**: Users can upload their own images for virtual try-on.
- **Region Selection**: Users can select whether they want to try on clothing for the upper or lower body.
- **Prompt Input**: Users can input specific prompts for the clothing they wish to try on.
- **Virtual Try-On Processing**: The application processes the uploaded image and applies the selected clothing style.
- **Result Display**: Users can view the final try-on image along with the mask image used during the inpainting process.

## Project Structure

```
virtual-tryon-app
├── src
│   ├── app.py                # Main entry point for the Flask application
│   ├── templates             # HTML templates for rendering pages
│   │   ├── index.html        # Form for image upload and input
│   │   └── result.html       # Display results of the virtual try-on
│   ├── static                # Static files (CSS, JS)
│   │   ├── css
│   │   │   └── styles.css    # Styles for the application
│   │   └── js
│   │       └── main.js       # JavaScript for client-side interactions
│   ├── utils                 # Utility functions for image processing and virtual try-on
│   │   ├── image_processing.py# Functions for image manipulation
│   │   └── virtual_tryon.py  # Logic for virtual try-on and inpainting
│   └── config.py             # Configuration settings (API keys, constants)
├── .env                       # Environment variables (API keys, etc.)
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation
```

## Setup Instructions

1. **Clone the repository**:
   ```
   git clone <repository-url>
   cd virtual-tryon-app
   ```

2. **Create a virtual environment**:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   Create a `.env` file in the root directory and add your API keys and other sensitive information.

5. **Run the application**:
   ```
   python src/app.py
   ```

6. **Access the application**:
   Open your web browser and go to `http://127.0.0.1:5000`.

## Usage

- Upload an image using the provided form.
- Select the region for the virtual try-on (upper or lower).
- Input your clothing prompt.
- Submit the form to see the results.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.