
// =================================
// QUICKBITE - MENU JAVASCRIPT
// =================================

const FOOD_ITEMS = [
    {
        id: 1,
        name: "Chicken Burger",
        category: "Burger",
        price: 149,
        description: "Juicy chicken burger with fresh vegetables.",
        image: "images/food/chicken-burger.jpg"
    },
    {
        id: 2,
        name: "Cheese Pizza",
        category: "Pizza",
        price: 249,
        description: "Delicious pizza loaded with cheese.",
        image: "images/food/cheese-pizza.jpg"
    },
    {
        id: 3,
        name: "Veg Burger",
        category: "Burger",
        price: 99,
        description: "Crispy vegetable patty with tasty sauce.",
        image: "images/food/veg-burger.jpg"
    },
    {
        id: 4,
        name: "Chicken Biryani",
        category: "Biryani",
        price: 199,
        description: "Aromatic rice cooked with delicious spices.",
        image: "images/food/chicken-biryani.jpg"
    },
    {
        id: 5,
        name: "French Fries",
        category: "Snacks",
        price: 89,
        description: "Golden crispy potato fries.",
        image: "images/food/french-fries.jpg"
    },
    {
        id: 6,
        name: "Chocolate Cake",
        category: "Dessert",
        price: 129,
        description: "Soft chocolate cake with rich chocolate.",
        image: "images/food/chocolate-cake.jpg"
    }
];

// Display food items
function displayFoodItems(items) {
    const foodContainer =
        document.getElementById("foodContainer") ||
        document.querySelector(".food-grid");

    if (!foodContainer) return;

    if (items.length === 0) {
        foodContainer.innerHTML =
            '<p class="empty-state">No food items found.</p>';
        return;
    }

    foodContainer.innerHTML = items.map(food => `
        <div class="food-card">
            <img src="${food.image}"
                 alt="${food.name}"
                 onerror="this.src='images/food/placeholder.jpg'">

            <div class="food-info">
                <h3>${food.name}</h3>
                <p>${food.description}</p>

                <div class="food-bottom">
                    <span class="food-price">
                        ₹${food.price}
                    </span>

                    <button class="add-btn"
                        onclick="addToCart(${food.id})">
                        Add +
                    </button>
                </div>
            </div>
        </div>
    `).join("");
}

// Add item to cart
function addToCart(foodId) {
    const food = FOOD_ITEMS.find(item => item.id === foodId);

    if (!food) return;

    let cart = JSON.parse(
        localStorage.getItem("quickbiteCart")
    ) || [];

    const existingItem = cart.find(item => item.id === foodId);

    if (existingItem) {
        existingItem.quantity += 1;
    } else {
        cart.push({
            ...food,
            quantity: 1
        });
    }

    localStorage.setItem(
        "quickbiteCart",
        JSON.stringify(cart)
    );

    if (typeof updateCartCount === "function") {
        updateCartCount();
    }

    alert(food.name + " added to cart!");
}

// Search food
function searchFood() {
    const searchInput = document.getElementById("searchInput");

    if (!searchInput) return;

    const searchText = searchInput.value.toLowerCase();

    const filteredItems = FOOD_ITEMS.filter(food =>
        food.name.toLowerCase().includes(searchText) ||
        food.category.toLowerCase().includes(searchText)
    );

    displayFoodItems(filteredItems);
}

// Filter food by category
function filterFood(category) {
    if (category === "All") {
        displayFoodItems(FOOD_ITEMS);
        return;
    }

    const filteredItems = FOOD_ITEMS.filter(food =>
        food.category === category
    );

    displayFoodItems(filteredItems);
}

// Initialize menu page
document.addEventListener("DOMContentLoaded", () => {
    if (document.querySelector(".food-grid") ||
        document.getElementById("foodContainer")) {
        displayFoodItems(FOOD_ITEMS);
    }

    const searchInput = document.getElementById("searchInput");

    if (searchInput) {
        searchInput.addEventListener("input", searchFood);
    }
});
