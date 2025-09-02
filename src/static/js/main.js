// filepath: virtual-tryon-app/virtual-tryon-app/src/static/js/main.js
document.addEventListener('DOMContentLoaded', function() {
    const uploadForm = document.getElementById('upload-form');
    const regionSelect = document.getElementById('region-select');
    const promptInput = document.getElementById('prompt-input');
    const submitButton = document.getElementById('submit-button');
    const resultContainer = document.getElementById('result-container');

    uploadForm.addEventListener('submit', function(event) {
        event.preventDefault();
        
        const formData = new FormData(uploadForm);
        const region = regionSelect.value;
        const prompt = promptInput.value;

        formData.append('region', region);
        formData.append('prompt', prompt);

        fetch('/process', {
            method: 'POST',
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                displayResults(data.finalImage, data.maskImage);
            } else {
                alert('Error processing the image. Please try again.');
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('An error occurred. Please try again.');
        });
    });

    function displayResults(finalImage, maskImage) {
        resultContainer.innerHTML = `
            <h2>Virtual Try-On Result</h2>
            <h3>Final Image</h3>
            <img src="${finalImage}" alt="Final Try-On Image" />
            <h3>Mask Image</h3>
            <img src="${maskImage}" alt="Mask Image" />
        `;
    }
});