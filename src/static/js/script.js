/**
 * NexusVision Core Application Logic
 * Handles drag-and-drop, API integration, and view state management.
 */

document.addEventListener('DOMContentLoaded', () => {
    // State Elements
    const views = {
        upload: document.getElementById('upload-view'),
        processing: document.getElementById('processing-view'),
        results: document.getElementById('results-view')
    };

    // Upload Elements
    const dropZone = document.getElementById('drop-zone');
    const fileInput = document.getElementById('file-input');
    const browseBtn = document.getElementById('browse-btn');

    // Processing Elements
    const imagePreview = document.getElementById('image-preview');
    const cancelBtn = document.getElementById('cancel-btn');
    const analyzeBtn = document.getElementById('analyze-btn');
    const loadingOverlay = document.getElementById('loading-overlay');
    const scanLine = document.querySelector('.scan-line');
    const progressBar = document.getElementById('loading-progress');

    // Results Elements
    const resultImage = document.getElementById('result-image');
    const resultClass = document.getElementById('result-class');
    const resultConfidenceText = document.getElementById('result-confidence-text');
    const resultConfidenceBar = document.getElementById('result-confidence-bar');
    const guidanceText = document.getElementById('guidance-text');
    const newAnalysisBtn = document.getElementById('new-analysis-btn');

    // Error Elements
    const errorBanner = document.getElementById('error-banner');
    const errorText = document.getElementById('error-text');
    const closeErrorBtn = document.getElementById('close-error');

    // Simulation Elements
    const simBtn = document.getElementById('sim-btn');

    let currentFile = null;

    // ==========================================
    // View State Management
    // ==========================================
    function setView(viewName) {
        Object.values(views).forEach(v => v.classList.add('hidden'));
        views[viewName].classList.remove('hidden');
        errorBanner.classList.add('hidden'); // Clear errors on view change
    }

    // ==========================================
    // File Handling
    // ==========================================
    function handleFile(file) {
        if (!file || !file.type.startsWith('image/')) {
            showError('Please upload a valid image file (JPEG, PNG, WEBP).');
            return;
        }

        currentFile = file;
        
        // Show preview
        const reader = new FileReader();
        reader.onload = (e) => {
            imagePreview.src = e.target.result;
            resultImage.src = e.target.result;
            setView('processing');
        };
        reader.readAsDataURL(file);
    }

    // Drag and Drop Events
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, preventDefaults, false);
    });

    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }

    ['dragenter', 'dragover'].forEach(eventName => {
        dropZone.addEventListener(eventName, () => {
            dropZone.classList.add('dragover');
        });
    });

    ['dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, () => {
            dropZone.classList.remove('dragover');
        });
    });

    dropZone.addEventListener('drop', (e) => {
        const file = e.dataTransfer.files[0];
        handleFile(file);
    });

    // Click Events
    dropZone.addEventListener('click', (e) => {
        if(e.target !== browseBtn) fileInput.click();
    });

    browseBtn.addEventListener('click', () => {
        fileInput.click();
    });

    fileInput.addEventListener('change', function() {
        if (this.files.length) {
            handleFile(this.files[0]);
        }
    });

    // ==========================================
    // Processing Actions
    // ==========================================
    cancelBtn.addEventListener('click', () => {
        currentFile = null;
        fileInput.value = '';
        setView('upload');
    });

    analyzeBtn.addEventListener('click', async () => {
        if (!currentFile) return;

        // UI State: Loading
        loadingOverlay.classList.remove('hidden');
        scanLine.classList.add('active');
        
        // Fake Progress Animation
        let progress = 0;
        progressBar.style.width = '0%';
        const interval = setInterval(() => {
            progress += Math.random() * 15;
            if (progress > 85) clearInterval(interval); // hold at 85% until fetch completes
            progressBar.style.width = Math.min(progress, 85) + '%';
        }, 300);

        // Prepare Data
        const formData = new FormData();
        formData.append('image', currentFile);

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                body: formData
            });

            clearInterval(interval);
            progressBar.style.width = '100%';

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || `HTTP Error ${response.status}`);
            }

            // Small delay to let progress bar hit 100% smoothly
            setTimeout(() => {
                displayResults(data);
                loadingOverlay.classList.add('hidden');
                scanLine.classList.remove('active');
            }, 500);

        } catch (error) {
            clearInterval(interval);
            showError('Analysis Failed: ' + error.message);
            loadingOverlay.classList.add('hidden');
            scanLine.classList.remove('active');
        }
    });

    // ==========================================
    // Results Display
    // ==========================================
    function displayResults(data) {
        // Set basic data
        resultClass.textContent = data.label;
        
        const confPercent = (data.confidence * 100).toFixed(2);
        resultConfidenceText.textContent = `${confPercent}%`;
        
        // Set Confidence Bar width & color
        setTimeout(() => {
            resultConfidenceBar.style.width = `${confPercent}%`;
            
            if (data.confidence < 0.65) {
                resultConfidenceBar.style.backgroundColor = 'var(--danger)';
                guidanceText.textContent = "Low confidence detection. Visual verification strongly recommended. Subject may be obscured or not a standard traffic sign.";
            } else if (data.confidence < 0.85) {
                resultConfidenceBar.style.backgroundColor = 'var(--warning)';
                guidanceText.textContent = "Moderate confidence. The system believes this is correct, but lighting or angle might be affecting accuracy.";
            } else {
                resultConfidenceBar.style.backgroundColor = 'var(--success)';
                guidanceText.textContent = "High confidence identification. Standard protocol applies.";
            }
        }, 100);

        setView('results');
    }

    newAnalysisBtn.addEventListener('click', () => {
        currentFile = null;
        fileInput.value = '';
        resultConfidenceBar.style.width = '0%'; // Reset bar
        setView('upload');
    });

    // ==========================================
    // Error Handling
    // ==========================================
    function showError(message) {
        errorText.textContent = message;
        errorBanner.classList.remove('hidden');
        
        // Auto hide after 8s
        setTimeout(() => {
            errorBanner.classList.add('hidden');
        }, 8000);
    }

    closeErrorBtn.addEventListener('click', () => {
        errorBanner.classList.add('hidden');
    });

    // ==========================================
    // Simulation Mode
    // ==========================================
    if(simBtn) {
        simBtn.addEventListener('click', async () => {
            const images = ['/static/sample_signs/stop.png', '/static/sample_signs/yield.png', '/static/sample_signs/speed_50.png'];
            
            for (let url of images) {
                // UI State: Loading
                setView('processing');
                loadingOverlay.classList.remove('hidden');
                scanLine.classList.add('active');
                progressBar.style.width = '30%';

                try {
                    // Fetch image to file
                    const res = await fetch(url);
                    const blob = await res.blob();
                    const file = new File([blob], url.split('/').pop(), {type: blob.type});
                    currentFile = file;

                    // show preview
                    imagePreview.src = url;
                    resultImage.src = url;

                    const formData = new FormData();
                    formData.append('image', file);

                    const response = await fetch('/predict', {
                        method: 'POST',
                        body: formData
                    });
                    const data = await response.json();
                    
                    if (response.ok) {
                        progressBar.style.width = '100%';
                        await new Promise(r => setTimeout(r, 500)); // wait for progress bar
                        displayResults(data);
                        loadingOverlay.classList.add('hidden');
                        scanLine.classList.remove('active');
                    } else {
                        showError(data.error || 'Simulation Error');
                        break;
                    }
                } catch(e) {
                    showError(e.message);
                    break;
                }

                // wait a few seconds before next image
                await new Promise(r => setTimeout(r, 4000));
            }
            
            // Revert to upload state after simulation
            setTimeout(() => {
                currentFile = null;
                fileInput.value = '';
                resultConfidenceBar.style.width = '0%';
                setView('upload');
            }, 5000);
        });
    }
});
