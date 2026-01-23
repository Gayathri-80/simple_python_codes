

# Python Object-Oriented Programming (OOP) Examples

## 📌 Project Overview

This repository contains a collection of **Python programs demonstrating core Object-Oriented Programming (OOP) concepts**.
Each file focuses on a specific OOP feature such as **classes, objects, inheritance, abstraction, method overriding, polymorphism, and multiple inheritance**.

These programs are ideal for **students learning Python OOP**, **lab experiments**, and **interview preparation**.

---

## 📂 Files Description

### 1️⃣ Abstraction using Abstract Base Classes

**File:** `shape_rectangle.py`

* Demonstrates **abstraction** using the `ABC` module.
* Defines an abstract class `shape` with an abstract method `area()`.
* Implements `rectangle` class to calculate and display area.

**Concepts Covered:**

* Abstract classes
* Method implementation
* Runtime behavior

---

### 2️⃣ Class and Object Basics

**File:** `college.py`

* Demonstrates **class variables and instance variables**.
* Shows dynamic attribute creation.
* Displays how objects access class-level data.

**Concepts Covered:**

* Class attributes
* Instance attributes
* Object creation
* Dynamic attributes

---

### 3️⃣ Single Inheritance Example

**File:** `vehicle_scooty.py`

* Base class `vehicle` contains general details.
* Child class `scooty` adds specific features.
* Demonstrates inheritance and method usage.

**Concepts Covered:**

* Single inheritance
* Attribute inheritance
* Method calling

---

### 4️⃣ Method Overloading using Default Arguments

**File:** `person_calci.py`

* Shows how **Python simulates method overloading** using default parameters.
* Combines strings dynamically.

**Concepts Covered:**

* Polymorphism
* Default arguments
* Flexible function calls

---

### 5️⃣ Method Overriding (Last Definition Rule)

**File:** `calci_overload.py`

* Demonstrates that **Python does not support traditional method overloading**.
* Only the **last defined method** is executed.

**Concepts Covered:**

* Function overriding
* Python method resolution

---

### 6️⃣ Multilevel Inheritance

**File:** `vehicle_car.py`

* `vehicle → Bike → car`
* Shows how properties flow through multiple inheritance levels.

**Concepts Covered:**

* Multilevel inheritance
* Code reusability
* Hierarchical structure

---

### 7️⃣ Inheritance with Display Method

**File:** `vehicle_bike.py`

* Simple inheritance example with data display.
* Demonstrates attribute access from parent class.

**Concepts Covered:**

* Parent-child relationship
* Method usage

---

### 8️⃣ Multiple Inheritance Example

**File:** `super_spy_number.py`

* Uses **multiple inheritance**.
* Combines digit count and digit sum logic.
* Checks if a number satisfies a custom condition




# Sliding Window Algorithms in Python

This repository contains multiple Python programs that demonstrate **Sliding Window technique** on arrays and strings. These programs solve common algorithmic problems such as:

* Finding the **first positive element** in every window
* Calculating **sum of elements** in k-sized subarrays
* Counting **distinct characters** in every substring of size k
* Finding the **maximum element** in every window of size k

These programs are useful for **Data Structures & Algorithms (DSA)** practice and interview preparation.




### First Positive Element in Every Window

* Uses a **queue-based sliding window approach**
* Prints the **first positive number** in every window of size `k`
* Prints `0` if no positive number exists in a window

**Example:**

```text
Input: [70, -74, 106, -86, 108, -68], k = 3
Output: 70 106 106 ...






###  Sum of Elements in Every K-Sized Subarray (Brute Force)

* Uses **nested loops**
* Calculates the **sum of each subarray of size k**
* Less efficient compared to optimized sliding window

---




###  Number of Distinct Characters in Every Substring

📌 All three files implement the **same logic**.

* Uses **dictionary (hash map)** to track frequency
* Applies **sliding window** on a string
* Prints the **count of distinct characters** in each substring of size `k`

**Example:**

```text
Input: aabcdaabbc, k = 3
Output: 2 3 3 2 2 2 2 2




###  **Maximum Element in Every Window**

📌 Both files contain the **same implementation**.

* Uses a **deque (queue) technique**
* Maintains elements in decreasing order
* Efficient **O(n)** solution for maximum in sliding window

**Example:**

```text
Input: [70, 74, 106, 86, 108, 68], k = 3
Output: 106 106 108 ...


***Table of Contents***

Searching Algorithms

Sliding Window Problems

Data Structures

Searching Algorithms
1. Linear Search

Description: Iterates through a list of integers to find a specific key.

Features:

Accepts comma-separated input.

Returns the index of the key if found, or a "not present" message.

Files: Contains three identical implementations of the linear search logic.

2. Binary Search (Descending Order)

Description: Implements the Binary Search algorithm specifically for arrays sorted in descending order.

Time Complexity: O(log n)

Logic:

If mid < key: Checks the left half (since the array is descending, larger numbers are on the left).

If mid > key: Checks the right half.

3. Find Missing Element (Sorted Array)

Description: Finds the missing integer in a sequence of sorted numbers (e.g., 1, 2, 4, 5 -> Missing: 3).

Technique: Implements an optimized approach using Binary Search logic to find the missing element in O(log n) time, contrasting it with a commented-out O(n) linear approach.

4. Count Ones in Binary Array

Description: Counts the number of 1s in a binary array that is sorted in descending order (e.g., [1, 1, 1, 0, 0]).

Technique: Uses Binary Search to find the transition point between 1 and 0 to determine the count efficiently.

Sliding Window Problems
1. Sliding Window Minimum

Description: Finds the minimum element within a sliding window of size k moving across an array.

Logic: Uses a deque-like structure to maintain indices/values of potential minimums, ensuring efficient retrieval of the minimum for every window position.

2. Max Distinct Elements in Window

Description: Analysis of a string to find a substring of fixed length k that contains the highest number of distinct characters.

Logic: Uses a dictionary (hash map) to track character frequency within the current window and updates the result whenever the window shifts.

Data Structures
1. Queue Implementation (Menu Driven)

Description: A console-based menu program to simulate Queue operations.

Operations Supported:

Enqueue (Add element)

Dequeue (Remove element)

Peek (View front element)

Check if Empty

Display all elements

Note: The script uses Python lists to simulate FIFO (First-In-First-Out) behavior.
