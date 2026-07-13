// API Configuration
// After deploying backend to Render, update this URL
const API_CONFIG = {
    BASE_URL: 'http://localhost:5000',  // Change to: https://your-app-name.onrender.com
    ENDPOINTS: {
        ANALYZE: '/analyze',
        ANALYZE_IMAGE: '/analyze_image',
        MODELS: '/models'
    }
};

// Helper function to get full API URL
function getApiUrl(endpoint) {
    return API_CONFIG.BASE_URL + API_CONFIG.ENDPOINTS[endpoint];
}
