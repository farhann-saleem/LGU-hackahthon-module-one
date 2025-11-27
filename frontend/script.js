document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('predictionForm');
    const submitBtn = document.getElementById('submitBtn');
    const resultContainer = document.getElementById('resultContainer');
    const predictedYieldSpan = document.getElementById('predictedYield');
    const errorContainer = document.getElementById('errorContainer');
    const errorMessage = document.getElementById('errorMessage');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        // Reset UI
        resultContainer.classList.add('hidden');
        errorContainer.classList.add('hidden');
        submitBtn.disabled = true;
        submitBtn.textContent = 'Predicting...';

        // Gather form data
        const formData = new FormData(form);
        const data = {
            rainfall_mm: parseFloat(formData.get('rainfall_mm')),
            temperature_celsius: parseFloat(formData.get('temperature_celsius')),
            fertilizer_used: parseInt(formData.get('fertilizer_used')),
            irrigation_used: parseInt(formData.get('irrigation_used')),
            days_to_harvest: parseInt(formData.get('days_to_harvest')),
            region: formData.get('region'),
            soil_type: formData.get('soil_type'),
            crop: formData.get('crop'),
            weather_condition: formData.get('weather_condition')
        };

        try {
            const response = await fetch('http://localhost:8000/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data)
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.detail || 'Prediction failed');
            }

            const result = await response.json();
            
            // Display result
            predictedYieldSpan.textContent = result.predicted_yield.toFixed(2);
            resultContainer.classList.remove('hidden');
            
            // Scroll to result
            resultContainer.scrollIntoView({ behavior: 'smooth' });

        } catch (error) {
            console.error('Error:', error);
            errorMessage.textContent = error.message || 'An unexpected error occurred. Please try again.';
            errorContainer.classList.remove('hidden');
        } finally {
            submitBtn.disabled = false;
            submitBtn.textContent = 'Predict Yield';
        }
    });
});
