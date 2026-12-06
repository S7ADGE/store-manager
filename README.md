# 🛒 Store Manager

A Python-based Store Management System built with Object-Oriented Programming (OOP) principles. This project provides a command-line interface for managing products, handling customer shopping carts, and processing purchases.

The project focuses on clean code, separation of responsibilities, input validation, and practical OOP concepts.

## ✨ Features

### 🔐 Store Manager
- Manager authentication.
- Add new products to the store.
- Prevent duplicate product entries.
- Validate product names, prices, and stock quantities.

### 🛍️ Customer Portal
- Browse available products.
- Add products to the shopping cart.
- Remove products from the cart.
- View cart items and total price.
- Checkout and display the final invoice.
- Automatically restore product stock when items are removed or the customer leaves without checking out.

### 📦 Product Management
- Dedicated `Product` class.
- Property-based attribute access with getters and setters.
- Centralized validation for product attributes.
- Automatic stock management.

### 🧱 Code Structure
- Object-Oriented Programming.
- Separation of CLI and business logic.
- Reusable input-validation utilities.
- Custom exception handling.
- Modular project structure.

## 🗂️ Project Structure

```text
store-manager/
│
├── main.py
├── store.py
│
├── cli/
│   ├── __init__.py
│   ├── main_menu.py
│   ├── manager_menu.py
│   ├── customer_menu.py
│   └── utilit.py
│
├── models/
│   ├── __init__.py
│   ├── product.py
│   ├── cart.py
│   ├── cartitem.py
│   └── manager.py
│
├── .gitignore
└── README.md
```

## ⚙️ Requirements

- Python 3.10 or higher
- No external dependencies required.

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/S7ADGE/store-manager.git
```

### 2. Navigate to the project directory

```bash
cd store-manager
```

### 3. Run the application

```bash
python3 main.py
```

## 🔑 Manager Login

The current development version uses predefined manager credentials:

| Field | Value |
|---|---|
| Username | `admin` |
| Password | `1234` |

> **Note:** These are demo credentials for the current version, not a production-ready authentication system.

## 🛠️ Technologies & Concepts

- Python
- Object-Oriented Programming (OOP)
- Classes and Objects
- Properties, Getters & Setters
- Static Methods
- Type Hints
- Exception Handling
- Modular Programming
- Python Packages and Imports

## 🗺️ Future Updates

The following features are planned for future versions:

- [ ] **Product Editing:** Allow managers to update existing product information.
- [ ] **Product Categories:** Organize products into different categories.
- [ ] **Customer Sign Up & Login:** Introduce customer registration and authentication.
- [ ] **Customer Sessions & Purchase History:** Support multiple customer accounts, login/logout functionality, and individual purchase histories.
- [ ] **JSON Data Persistence:** Implement loading and saving store data using JSON files.

## 🎯 Project Goals

This project is part of my journey to improve my Python programming skills and apply software development principles in a practical application.

The main goal is to build a maintainable and extensible system while continuously improving code quality and project architecture.

---

**Developed by [S7ADGE](https://github.com/S7ADGE)**