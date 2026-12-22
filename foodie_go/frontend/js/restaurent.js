
// =================================
// QUICKBITE - RESTAURANT JAVASCRIPT
// =================================

const RESTAURANTS = [
    {
        id: 1,
        name: "Spicy Kitchen",
        cuisine: "Indian, Biryani",
        rating: 4.5,
        deliveryTime: "25-35 min",
        image: "images/restaurants/spicy-kitchen.jpg"
    },
    {
        id: 2,
        name: "Pizza Palace",
        cuisine: "Pizza, Italian",
        rating: 4.3,
        deliveryTime: "30-40 min",
        image: "images/restaurants/pizza-palace.jpg"
    },
    {
        id: 3,
        name: "Burger House",
        cuisine: "Burgers, Fast Food",
        rating: 4.2,
        deliveryTime: "20-30 min",
        image: "images/restaurants/burger-house.jpg"
    }
];

function displayRestaurants() {
    const container = document.getElementById("restaurantContainer");

    if (!container) return;

    container.innerHTML = RESTAURANTS.map(restaurant => `
        <div class="food-card">
            <img src="${restaurant.image}"
                 alt="${restaurant.name}">

            <div class="food-info">
                <h3>${restaurant.name}</h3>
                <p>${restaurant.cuisine}</p>
                <p>⭐ ${restaurant.rating}</p>
                <p>${restaurant.deliveryTime}</p>
            </div>
        </div>
    `).join("");
}

document.addEventListener("DOMContentLoaded", displayRestaurants);
