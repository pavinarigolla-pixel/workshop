
// =================================
// QUICKBITE - CHECKOUT JAVASCRIPT
// =================================

document.addEventListener("DOMContentLoaded", () => {
    displayCheckoutSummary();

    const checkoutForm = document.getElementById("checkoutForm");

    if (checkoutForm) {
        checkoutForm.addEventListener("submit", placeOrder);
    }
});

// Display checkout total
function displayCheckoutSummary() {
    const cart = JSON.parse(
        localStorage.getItem("quickbiteCart")
    ) || [];

    const summary = document.getElementById("checkoutSummary");

    if (!summary) return;

    if (cart.length === 0) {
        summary.innerHTML = "<p>Your cart is empty.</p>";
        return;
    }

    const subtotal = cart.reduce(
        (sum, item) => sum + item.price * item.quantity,
        0
    );

    const delivery = 30;
    const total = subtotal + delivery;

    summary.innerHTML = `
        <h3>Order Summary</h3>

        ${cart.map(item => `
            <div class="summary-line">
                <span>${item.name} × ${item.quantity}</span>
                <span>₹${item.price * item.quantity}</span>
            </div>
        `).join("")}

        <div class="summary-line">
            <span>Subtotal</span>
            <span>₹${subtotal}</span>
        </div>

        <div class="summary-line">
            <span>Delivery Fee</span>
            <span>₹${delivery}</span>
        </div>

        <div class="summary-total">
            <span>Total</span>
            <span>₹${total}</span>
        </div>
    `;
}

// Place demo order
function placeOrder(event) {
    event.preventDefault();

    const cart = JSON.parse(
        localStorage.getItem("quickbiteCart")
    ) || [];

    if (cart.length === 0) {
        alert("Your cart is empty!");
        return;
    }

    const form = event.target;

    if (!form.reportValidity()) return;

    const formData = new FormData(form);

    const subtotal = cart.reduce(
        (sum, item) => sum + item.price * item.quantity,
        0
    );

    const order = {
        id: "QB" + Date.now(),
        customer: formData.get("name"),
        phone: formData.get("phone"),
        address: formData.get("address"),
        items: cart,
        total: subtotal + 30,
        status: "Order Placed",
        date: new Date().toLocaleString()
    };

    const orders = JSON.parse(
        localStorage.getItem("quickbiteOrders")
    ) || [];

    orders.push(order);

    localStorage.setItem(
        "quickbiteOrders",
        JSON.stringify(orders)
    );

    localStorage.removeItem("quickbiteCart");

    alert("Your order has been placed successfully!");

    window.location.href = "my-orders.html";
}
