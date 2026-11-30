# Labratory-supply-tracker-

How to Run: 

1. Open each file in order on Spyder. (SupplyItem.py, Feature1.py, Feature2.py, Feature3.py, Feature4.py, Feature5.py, main.py)
2. Run main.py
3. Enter the number of items and their details when prompted.
4. Use the numbered menu to manage lab supplies across different locations.
5. Use the Save and Load options to store and retrieve inventory records.

 Menu Choices: 
1. Display all items (and ther details).
2. Search for an item by its name or ID.
3. Search for items by location.
4. Check the total stock of an item.
5. Check whether an item's total stock is below its minimum stock.
6. Issue stock from a selected location.
7. Add stock to a selected location.
8. Transfer stock between two different locations.
9. Generate a low-stock report and calculate restocking costs for a selected location.
10. Save inventory records to a local file (supplies.txt).
11. Load inventory records to a local file (supplies.txt).
12. Exit the program.

How to Test: 
- Test valid inputs for all features and verify that inventory records are updated correctly.
- Test invalid inputs, including negative quantities, duplicate item IDs, unknown items or locations, and transfers exceeding available stock.
- Test boundary values, such as issuing or transferring the exact available stock and checking quantities equal to the minimum stock level.
- Test the program with an empty inventory.
- Test saving and loading inventory records.
- Test loading records when the save file is missing and verify that the program displays an appropriate error message without crashing.

  
Who Did What: 
- Riana: [SupplyItem, Feature 1, Feature 2, Feature 3]
- Nai: [Feature 3, Feature 4, Feature 5, Main] 
