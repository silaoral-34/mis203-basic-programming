## Week 08

AI Tool Used: Gemini
Prompt Used: Help build the three-file Campus Cafe Order Desk program in Python with menu display, order taking, stock updates, order history, report generation, and text file storage.
What did you change? I adjusted the code to keep the functions shorter and closer to my own coding style so every part is clear to me.
Tests:
1. Discount boundary: Checked a 299.00 TRY subtotal with no discount (0.00 TRY) and a 300.00 TRY or higher subtotal with a 10% discount.
2. Invalid menu line and missing menu file: Added a broken line in menu.txt to confirm it is skipped, and renamed menu.txt briefly to verify the program exits cleanly without crashing.
3. Restart persistence: Ran the program across two sessions and checked that past orders, updated stock levels, and report numbers stay saved.
Why three files? cafe.py defines the MenuItem and Order classes, storage.py manages reading and writing the text files, and main.py handles commands and user input. Keeping these tasks separate makes each file easier to read and update than putting everything into one big file.
