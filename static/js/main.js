document.addEventListener('DOMContentLoaded', () => {
    const dropArea = document.getElementById('drop-area');
    const fileInput = document.getElementById('file-input');
    const previewContainer = document.getElementById('preview-container');
    const imagePreview = document.getElementById('image-preview');
    const btnRemove = document.getElementById('btn-remove');
    const btnDetect = document.getElementById('btn-detect');
    const loader = document.getElementById('loader');
    const resultContainer = document.getElementById('result-container');
    const viewDetailsBtn = document.getElementById('view-details');
    const modal = document.getElementById('details-modal');
    const closeModal = document.querySelector('.close-modal');

    let selectedFile = null;

    // --- Drag and Drop ---
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropArea.addEventListener(eventName, preventDefaults, false);
    });

    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }

    ['dragenter', 'dragover'].forEach(eventName => {
        dropArea.addEventListener(eventName, () => dropArea.classList.add('dragover'), false);
    });

    ['dragleave', 'drop'].forEach(eventName => {
        dropArea.addEventListener(eventName, () => dropArea.classList.remove('dragover'), false);
    });

    dropArea.addEventListener('drop', handleDrop, false);

    function handleDrop(e) {
        const dt = e.dataTransfer;
        const files = dt.files;
        handleFiles(files);
    }

    fileInput.addEventListener('change', (e) => handleFiles(e.target.files));

    function handleFiles(files) {
        if (files.length > 0) {
            selectedFile = files[0];
            const reader = new FileReader();
            reader.onload = (e) => {
                imagePreview.src = e.target.result;
                dropArea.classList.add('hidden');
                previewContainer.classList.remove('hidden');
            };
            reader.readAsDataURL(selectedFile);
        }
    }

    btnRemove.addEventListener('click', () => {
        selectedFile = null;
        fileInput.value = '';
        previewContainer.classList.add('hidden');
        dropArea.classList.remove('hidden');
        resultContainer.classList.add('hidden');
    });

    // --- Detection ---
    btnDetect.addEventListener('click', async () => {
        if (!selectedFile) return;

        const formData = new FormData();
        formData.append('file', selectedFile);

        previewContainer.classList.add('hidden');
        loader.classList.remove('hidden');
        resultContainer.classList.add('hidden');

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();
            loader.classList.add('hidden');

            if (data.error) {
                alert(data.error);
                previewContainer.classList.remove('hidden');
            } else {
                showResult(data);
            }
        } catch (error) {
            console.error('Error:', error);
            alert('An error occurred during detection.');
            loader.classList.add('hidden');
            previewContainer.classList.remove('hidden');
        }
    });

    async function showResult(data) {
        document.getElementById('result-name').textContent = data.disease;
        document.getElementById('confidence-text').textContent = data.confidence + '%';
        document.getElementById('confidence-bar').style.width = data.confidence + '%';
        document.getElementById('reference-image').src = data.image_url;

        // Fetch and Show Full Report immediately
        try {
            const response = await fetch(`/disease/${data.disease}`);
            const details = await response.json();

            const reportBody = document.getElementById('full-report');
            reportBody.innerHTML = `
                <div class="result-grid" style="grid-template-columns: 1fr; margin-top: 20px;">
                    <div class="detail-section">
                        <h3><i class="fas fa-info-circle"></i> Description</h3>
                        <p style="font-size: 1.1rem; color: #4A5568;">${details.description}</p>
                    </div>
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 30px; margin-top: 20px;">
                        <div class="detail-section">
                            <h3><i class="fas fa-microscope"></i> Causes</h3>
                            <p>${details.causes}</p>
                        </div>
                        <div class="detail-section">
                            <h3><i class="fas fa-stethoscope"></i> Symptoms</h3>
                            <p>${details.symptoms}</p>
                        </div>
                    </div>
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 30px; margin-top: 20px;">
                        <div class="detail-section" style="border-left-color: var(--success-color);">
                            <h3><i class="fas fa-pills"></i> Treatments & Medications</h3>
                            <p><strong>Commonly used:</strong> ${details.treatments}</p>
                        </div>
                        <div class="detail-section" style="border-left-color: var(--primary-color);">
                            <h3><i class="fas fa-user-md"></i> Recommended Specialist</h3>
                            <p>You should consult a: <strong>${details.doctor_type}</strong></p>
                        </div>
                    </div>
                    <div class="detail-section">
                        <h3><i class="fas fa-shield-alt"></i> Precautions (Do's & Don'ts)</h3>
                        <p>${details.precautions}</p>
                    </div>
                    <div class="detail-section">
                        <h3><i class="fas fa-home"></i> Home Remedies</h3>
                        <p>${details.home_remedies}</p>
                    </div>
                    <div class="detail-section" style="border-left-color: var(--warning-color); background: #fffaf0; padding: 20px; border-radius: 12px;">
                        <h3><i class="fas fa-exclamation-circle"></i> When to consult a Doctor</h3>
                        <p>${details.when_to_consult}</p>
                    </div>
                </div>
            `;
        } catch (error) {
            console.error('Error fetching details:', error);
            document.getElementById('full-report').innerHTML = '<p>Error loading full medical report.</p>';
        }

        resultContainer.classList.remove('hidden');
        resultContainer.scrollIntoView({ behavior: 'smooth' });
    }

    closeModal.onclick = () => modal.classList.add('hidden');
    window.onclick = (e) => { if (e.target == modal) modal.classList.add('hidden'); };
});
