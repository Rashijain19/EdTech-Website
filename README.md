# 🎓 Pytest BDD Selenium Framework

## 📌 Project Overview

This repository contains an **end-to-end UI automation testing framework** built using **pytest-bdd** for an **EdTech web application**.

The project focuses on validating **educator workflows** such as login, content search, assignment creation, scheduling, and confirmation using a **BDD (Behavior Driven Development)** approach.

The framework is designed to be **scalable, readable, and easy to maintain**, following real-world QA automation standards.

---

## 🎯 Objectives

- Automate critical **educator-side workflows**
- Reduce manual regression effort
- Improve test readability using **Gherkin feature files**
- Implement a **modular and reusable automation structure**
- Align automation with business scenarios

---

## 🧪 Test Scenarios Covered

- Educator login validation
- Search functionality for textbooks (e.g. *Science Techbook*)
- Assigning PDF activities to students
- Selecting classroom students
- Scheduling assignments (start date selection)
- Assignment confirmation verification
- Student login validation (where applicable)

---

## 🛠 Tech Stack

- **Language:** Python  
- **Automation Tool:** Selenium WebDriver  
- **Test Framework:** pytest-bdd  
- **Test Design:** BDD (Gherkin)  
- **Architecture:** Page Object Model (POM)  
- **Browser:** Chrome  
- **Test Types:** Functional, Regression  

---

## 📂 Project Structure

```text
EdTech-Website/
│
├── features/
│   ├── environment.py
│   ├── VerifyAssignAndScheduleConfirmationBySearchTeacherLogin.feature
│   ├── VerifyLoginToTheEdtech.feature
│   └── VerifyStudentLogin.feature
│
├── steps/
│   ├── steps_def.py     # Step definitions
│   ├── locators.py      # UI element locators
│   └── data.py          # Test data
│
├── utils/
│   └── helper utilities (browser / reusable methods)
│
├── chromedriver-win64/
│   └── chromedriver.exe
│
├── conftest.py          # Pytest fixtures & setup
├── venv/                # Virtual environment
└── README.md

Scenario: Login to the EdTech as an Educator
  When Login to the Edtech with "username" and "password"
  Then Verify Educator lands on EdTech Home Page
