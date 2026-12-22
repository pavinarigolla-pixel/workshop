
// =================================
// QUICKBITE - MAIN JAVASCRIPT
// =================================

document.addEventListener("DOMContentLoaded", () => {
    updateCartCount();

    const yearElement = document.getElementById("currentYear");

    if (yearElement) {
        yearElement.textContent = new Date().getFullYear();
    }
});

// Get cart from localStorage
function getCart() {
    return JSON.parse(localStorage.getItem("quickbiteCart")) || [];
}

// Save cart to localStorage
function saveCart(cart) {
    localStorage.setItem("quickbiteCart", JSON.stringify(cart));
    updateCartCount();
}

// Update cart count in navbar
function updateCartCount() {
    const cart = getCart();

    const count = cart.reduce(
        (total, item) => total + item.quantity,
        0
    );

    document.querySelectorAll(".cart-count").forEach(element => {
        element.textContent = count;
    });
}

// Format price
function formatPrice(price) {
    return "₹" + Number(price).toFixed(2);
}

// Display message
function showMessage(message) {
    alert(message);
}
