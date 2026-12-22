
// =================================
// QUICKBITE - ORDERS JAVASCRIPT
// =================================

// Get saved orders
function getOrders() {
    return JSON.parse(
        localStorage.getItem("quickbiteOrders")
    ) || [];
}

// Display orders
function displayOrders() {
    const container = document.getElementById("ordersContainer");

    if (!container) return;

    const orders = getOrders();

    if (orders.length === 0) {
        container.innerHTML = `
            <div class="empty-state">
                <h2>No orders yet!</h2>
                <p>Your orders will appear here.</p>
                <a href="menu.html" class="primary-btn">
                    Order Now
                </a>
            </div>
        `;
        return;
    }

    container.innerHTML = orders.slice().reverse().map(order => `
        <div class="panel order-card">
            <h3>Order #${order.id}</h3>

            <p class="muted">${order.date}</p>

            <p>
                <strong>Total:</strong>
                ₹${order.total}
            </p>

            <p>
                <strong>Status:</strong>
                <span class="status">${order.status}</span>
            </p>

            <a class="primary-btn"
               href="order-tracking.html?id=${encodeURIComponent(order.id)}">
                Track Order
            </a>
        </div>
    `).join("");
}

// Display tracking details
function displayTracking() {
    const container = document.getElementById("trackingContainer");

    if (!container) return;

    const params = new URLSearchParams(window.location.search);
    const orderId = params.get("id");

    const orders = getOrders();

    const order = orders.find(item => item.id === orderId);

    if (!order) {
        container.innerHTML = `
            <div class="empty-state">
                <h2>Order not found</h2>
                <a href="my-orders.html" class="primary-btn">
                    View My Orders
                </a>
            </div>
        `;
        return;
    }

    const steps = [
        "Order Placed",
        "Preparing Food",
        "Out for Delivery",
        "Delivered"
    ];

    const currentStep = steps.indexOf(order.status);

    container.innerHTML = `
        <div class="panel">
            <h2>Order #${order.id}</h2>
            <p>Current Status: <strong>${order.status}</strong></p>

            <div class="tracking-steps">
                ${steps.map((step, index) => `
                    <div class="tracking-step">
                        <span>${index <= currentStep ? "✓" : "○"}</span>
                        <p>${step}</p>
                    </div>
                `).join("")}
            </div>
        </div>
    `;
}

document.addEventListener("DOMContentLoaded", () => {
    displayOrders();
    displayTracking();
});
