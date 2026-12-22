
// =================================
// QUICKBITE - CART JAVASCRIPT
// =================================

function getCartItems() {
    return JSON.parse(
        localStorage.getItem("quickbiteCart")
    ) || [];
}

function saveCartItems(cart) {
    localStorage.setItem(
        "quickbiteCart",
        JSON.stringify(cart)
    );

    if (typeof updateCartCount === "function") {
        updateCartCount();
    }
}

// Display cart
function displayCart() {
    const cartContainer = document.getElementById("cartContainer");

    if (!cartContainer) return;

    const cart = getCartItems();

    if (cart.length === 0) {
        cartContainer.innerHTML = `
            <div class="empty-state">
                <h2>Your cart is empty!</h2>
                <p>Add some delicious food to get started.</p>
                <a href="menu.html" class="primary-btn">
                    Explore Menu
                </a>
            </div>
        `;

        updateCartSummary();
        return;
    }

    cartContainer.innerHTML = cart.map(item => `
        <div class="cart-row">
            <img src="${item.image}" alt="${item.name}">

            <div class="cart-item-info">
                <h3>${item.name}</h3>
                <p>₹${item.price}</p>
            </div>

            <div class="qty-control">
                <button class="qty-btn"
                    onclick="changeQuantity(${item.id}, -1)">
                    -
                </button>

                <span>${item.quantity}</span>

                <button class="qty-btn"
                    onclick="changeQuantity(${item.id}, 1)">
                    +
                </button>
            </div>

            <strong>₹${item.price * item.quantity}</strong>

            <button class="remove-btn"
                onclick="removeFromCart(${item.id})">
                Remove
            </button>
        </div>
    `).join("");

    updateCartSummary();
}

// Change quantity
function changeQuantity(id, change) {
    let cart = getCartItems();

    const item = cart.find(food => food.id === id);

    if (!item) return;

    item.quantity += change;

    if (item.quantity <= 0) {
        cart = cart.filter(food => food.id !== id);
    }

    saveCartItems(cart);
    displayCart();
}

// Remove item
function removeFromCart(id) {
    const cart = getCartItems().filter(item => item.id !== id);

    saveCartItems(cart);
    displayCart();
}

// Calculate totals
function updateCartSummary() {
    const cart = getCartItems();

    const subtotal = cart.reduce(
        (total, item) => total + item.price * item.quantity,
        0
    );

    const delivery = subtotal > 0 ? 30 : 0;
    const total = subtotal + delivery;

    const subtotalElement = document.getElementById("subtotal");
    const deliveryElement = document.getElementById("deliveryFee");
    const totalElement = document.getElementById("total");

    if (subtotalElement) {
        subtotalElement.textContent = "₹" + subtotal;
    }

    if (deliveryElement) {
        deliveryElement.textContent = "₹" + delivery;
    }

    if (totalElement) {
        totalElement.textContent = "₹" + total;
    }
}

document.addEventListener("DOMContentLoaded", displayCart);
