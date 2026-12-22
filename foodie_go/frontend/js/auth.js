
// =================================
// QUICKBITE - AUTH JAVASCRIPT
// =================================

// Register user
function registerUser(event) {
    event.preventDefault();

    const form = event.target;

    if (!form.reportValidity()) return;

    const formData = new FormData(form);

    const name = formData.get("name");
    const email = formData.get("email");
    const password = formData.get("password");

    let users = JSON.parse(
        localStorage.getItem("quickbiteUsers")
    ) || [];

    const existingUser = users.find(
        user => user.email === email
    );

    if (existingUser) {
        alert("Email is already registered!");
        return;
    }

    users.push({
        name,
        email,
        password
    });

    localStorage.setItem(
        "quickbiteUsers",
        JSON.stringify(users)
    );

    alert("Registration successful!");

    window.location.href = "login.html";
}

// Login user
function loginUser(event) {
    event.preventDefault();

    const form = event.target;

    if (!form.reportValidity()) return;

    const formData = new FormData(form);

    const email = formData.get("email");
    const password = formData.get("password");

    const users = JSON.parse(
        localStorage.getItem("quickbiteUsers")
    ) || [];

    const user = users.find(
        item =>
            item.email === email &&
            item.password === password
    );

    if (!user) {
        alert("Invalid email or password!");
        return;
    }

    localStorage.setItem(
        "quickbiteCurrentUser",
        JSON.stringify(user)
    );

    alert("Welcome to QuickBite, " + user.name + "!");

    window.location.href = "index.html";
}

// Logout
function logoutUser() {
    localStorage.removeItem("quickbiteCurrentUser");

    alert("You have logged out.");

    window.location.href = "login.html";
}

// Attach form handlers
document.addEventListener("DOMContentLoaded", () => {
    const loginForm = document.getElementById("loginForm");
    const registerForm = document.getElementById("registerForm");

    if (loginForm) {
        loginForm.addEventListener("submit", loginUser);
    }

    if (registerForm) {
        registerForm.addEventListener("submit", registerUser);
    }
});
