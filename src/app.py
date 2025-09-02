from flask import Flask, render_template, request, redirect, url_for
import os
from utils.image_processing import load_image
from utils.virtual_tryon import process_virtual_tryon

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'image' not in request.files:
        return redirect(request.url)
    
    image_file = request.files['image']
    region = request.form['region']
    prompt = request.form['prompt']

    if image_file.filename == '':
        return redirect(request.url)

    image_path = os.path.join('static', 'uploads', image_file.filename)
    image_file.save(image_path)

    try:
        final_image, mask_image = process_virtual_tryon(image_path, region, prompt)
        return render_template('result.html', final_image=final_image, mask_image=mask_image)
    except Exception as e:
        return str(e)

if __name__ == '__main__':
    app.run(debug=True)