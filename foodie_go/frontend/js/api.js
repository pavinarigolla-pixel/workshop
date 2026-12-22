
// =================================
// QUICKBITE - API CONNECTION
// =================================

// Flask backend base URL
const API_BASE_URL = "http://127.0.0.1:5000/api";

// Generic API request
async function apiRequest(endpoint, method = "GET", data = null) {
    try {
        const options = {
            method: method,
            headers: {
                "Content-Type": "application/json"
            }
        };

        if (data) {
            options.body = JSON.stringify(data);
        }

        const response = await fetch(
            API_BASE_URL + endpoint,
            options
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.message || "API request failed");
        }

        return result;

    } catch (error) {
        console.error("API Error:", error.message);
        throw error;
    }
}

// Example API functions
async function getFoodFromBackend() {
    return await apiRequest("/food");
}

async function loginWithBackend(email, password) {
    return await apiRequest("/login", "POST", {
        email,
        password
    });
}

async function registerWithBackend(name, email, password) {
    return await apiRequest("/register", "POST", {
        name,
        email,
        password
    });
}
