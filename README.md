# mis203-basic-programming
week 01 

Name: Sıla 
Student number: 2404109014
Department: Management Information systems
Course Name: MIS203 Basic Programming

## AI Tool used 

AI Tool Used: ChatGPT

Prompt Used: Create a simple Python program that asks the user for their name,department,age,and career goal, then prints a short student profile.

What did you change?
I changed some parts of the code to make it easier to understand.

week 02
AI Tool:ChatGPT

Prompt Used: Help me write a python grade calculator program using while True,break,continue,lists,and if-elis-else according to the assignment requiremnets.

What did you change? l changed the code the match the assignment requirements and checked how break and contunie work

What does break do in your program?
Break stops the loop when the user enters q.

## Week 03

* **AI Tool Used:** ChatGPT

* **Prompt Used:** This week you will combine everything you have learned so far: input, type conversion, f-strings, loops, and conditions. Create a Python program named `ticket_office.py` for a cinema ticket office.

* **What did you change?**
  I created a cinema ticket program using input, loops, conditions, and f-strings. I also added age, day, and student validation and calculated the ticket price based on the rules.

* **Tests:**

  1. Input: Age 10, weekday, student yes → Result: Child ticket, 120.00 TRY.
  2. Input: Age 65, weekend, student no → Result: Senior ticket, 125.00 TRY.
  3. Input: Age 6, weekday, student yes → Result: Child ticket, 120.00 TRY.

* **Why does the order of the rules matter?**
The first matching rule is applied. For example, a 10-year-old student must be a Child because the Child rule comes before the Student rule.

   ## Week 04
# Detective Mystery Game

## Project Description
This is a simple detective game written in Python. A diamond has been stolen, and the player must find the thief by solving the mystery.

## How to Play
The player has two chances to guess the thief's name. There are three suspects: Alice, John, and Emma.

## Libraries Used
- `random`: Selects a random thief.
- `time`: Adds delays to the game.

## AI Tool Used
ChatGPT

## Prompt Used
Create a short detective mystery game in Python using at least two libraries.

## What did you change?
I reviewed the code and tested the game.  

**Week 08**

**AI Tool Used:** Gemini

**Prompt Used:** Help build the three-file Campus Cafe Order Desk program in Python with menu display, order taking, stock updates, order history, report generation, and text file storage.

**What did you change?** I adjusted the code to keep the functions shorter and closer to my own coding style so every part is clear to me.

**Tests:**
* **Discount boundary:** Checked a 299.00 TRY subtotal with no discount (0.00 TRY) and a 300.00 TRY or higher subtotal with a 10% discount.
* **Invalid menu line and missing menu file:** Added a broken line in `menu.txt` to confirm it is skipped, and renamed `menu.txt` briefly to verify the program exits cleanly without crashing.
* **Restart persistence:** Ran the program across two sessions and checked that past orders, updated stock levels, and report numbers stay saved.

**Why three files?** `cafe.py` defines the `MenuItem` and `Order` classes, `storage.py` manages reading and writing the text files, and `main.py` handles commands and user input. Keeping these tasks separate makes each file easier to read and update than putting everything into one big file.

