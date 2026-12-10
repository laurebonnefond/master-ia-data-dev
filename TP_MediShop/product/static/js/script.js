
// 1. CONFIGURATION ET VARIABLES

const API = "/api/products/";
let products = [];

const form = document.getElementById("product-form");
const container = document.getElementById("products");
const message = document.getElementById("message");

const csrfToken = document.querySelector(
    "[name=csrfmiddlewaretoken]"
).value;


// 2. COMMUNICATION AVEC L'API

async function apiRequest(url, method = "GET", data = null) {
    const options = {
        method: method,
        headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": csrfToken
        }
    };

    if (data !== null) {
        options.body = JSON.stringify(data);
    }

    const response = await fetch(url, options);

    if (!response.ok) {
        const error = await response.text();
        throw new Error(response.status + " : " + error);
    }

    if (response.status === 204) {
        return null;
    }

    return await response.json();
}


// 3. READ - RECUPERER LES PRODUITS

async function loadProducts() {
    try {
        const data = await apiRequest(API);
        products = data.products;
        displayProducts();
    } catch (error) {
        message.textContent = error.message;
    }
}


// 4. AFFICHER LES CARTES PRODUITS

function displayProducts() {
    container.replaceChildren();

    const search = document.getElementById("search")
        .value.toLowerCase();

    const filtered = products.filter(product =>
        product.name.toLowerCase().includes(search)
    );

    filtered.forEach(product => {
        const card = document.createElement("article");
        card.className = "product-card";

        const icon = document.createElement("div");
        icon.style.fontSize = "48px";

        const icons = {
            "Diagnostic": "🩺",
            "Surveillance": "🩹",
            "Soins": "🧰"
        };

        icon.textContent = icons[product.category] || "✚";

        const name = document.createElement("h3");
        name.textContent = product.name;

        const category = document.createElement("p");
        category.className = "category";
        category.textContent = product.category;

        const description = document.createElement("p");
        description.textContent = product.description;

        const price = document.createElement("p");
        price.className = "price";
        price.textContent =
            Number(product.price).toFixed(2) + " €";

        const stock = document.createElement("p");
        stock.textContent = "Stock : " + product.stock;

        const edit = document.createElement("button");
        edit.textContent = "Modifier";
        edit.className = "edit";
        edit.onclick = () => editProduct(product.id);

        const remove = document.createElement("button");
        remove.textContent = "Supprimer";
        remove.className = "delete";
        remove.onclick = () => deleteProduct(product.id);

        card.append(
            icon, name, category, description,
            price, stock, edit, remove
        );

        container.appendChild(card);
    });
}


// 5. CREATE ET UPDATE

form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const id = document.getElementById("product-id").value;

    const data = {
        name: document.getElementById("name").value,
        description: document.getElementById("description").value,
        category: document.getElementById("category").value,
        price: document.getElementById("price").value,
        stock: Number(document.getElementById("stock").value)
    };

    try {
        if (id) {
            await apiRequest(
                API + id + "/update/", "PATCH", data
            );
            resetForm();
            message.textContent = "Produit modifié avec succès.";
        } else {
            await apiRequest(API + "new/", "POST", data);
            resetForm();
            message.textContent = "Produit ajouté avec succès.";
        }

        await loadProducts();

    } catch (error) {
        message.textContent = error.message;
    }
});


// 6. PREPARER LA MODIFICATION

function editProduct(id) {
    const product = products.find(p => p.id === id);

    document.getElementById("product-id").value = product.id;
    document.getElementById("name").value = product.name;
    document.getElementById("description").value = product.description;
    document.getElementById("category").value = product.category;
    document.getElementById("price").value = product.price;
    document.getElementById("stock").value = product.stock;

    document.getElementById("form-title").textContent =
        "Modifier un produit";

    form.scrollIntoView({ behavior: "smooth" });
}


// 7. DELETE - SUPPRIMER UN PRODUIT

async function deleteProduct(id) {
    if (!confirm("Supprimer définitivement ce produit ?")) {
        return;
    }

    try {
        await apiRequest(API + id + "/delete/", "DELETE");
        resetForm();
        message.textContent = "Produit supprimé.";
        await loadProducts();
    } catch (error) {
        message.textContent = error.message;
    }
}


// 8. REINITIALISER LE FORMULAIRE

function resetForm() {
    form.reset();

    document.getElementById("product-id").value = "";

    document.getElementById("form-title").textContent =
        "Ajouter un produit";

    message.textContent = "";
}


// 9. EVENEMENTS ET DEMARRAGE

document.getElementById("cancel")
    .addEventListener("click", resetForm);

document.getElementById("search")
    .addEventListener("input", displayProducts);

loadProducts();
