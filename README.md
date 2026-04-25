# 📈 Dynamic Pricing & Demand Optimizer (Decision Science Engine)

## Overview
This project is an algorithmic Decision Support System designed to maximize retail profit margins by dynamically adjusting prices based on elasticity, competitor pricing, and market dependencies. It moves beyond simple data analysis by simulating real-world economic ripple effects using graph theory.

## Core Features & DSA Implemented
* **Algorithmic Price Optimization (Ternary Search):** Utilizes a mathematical Ternary Search algorithm (O(log3 N)) to find the absolute peak of the parabolic Profit vs. Price curve for any given item.
* **Urgent Action Dashboard (Max-Heaps):** Implements a Priority Queue (`heapq`) to scan thousands of products and isolate the Top 10 most profitable price-change opportunities in O(N log K) time.
* **Market Dependency Simulation (Directed Graphs & BFS):** Uses an Adjacency List to map relationships between products (e.g., Consoles -> Controllers). When a price drops, the system uses Breadth-First Search (BFS) to calculate and propagate the resulting demand surge across all connected products.

## Technology Stack
* **Language:** Python 3
* **Concepts:** Object-Oriented Programming (OOP), Graph Theory, Heaps, Algorithm Optimization.

## Example Output
The system generates a real-time terminal dashboard highlighting hidden profit opportunities and simulating market shifts:
> 🌊 RIPPLE EFFECT TRIGGERED BY PROD_0000 🌊
> -> PROD_0001 (Controller) demand changed by +24.0%.
> -> PROD_0002 (Batteries) demand changed by +7.2%.