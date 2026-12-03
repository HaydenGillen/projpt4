Also, include a README file that highlights the high-level design decisions made in your code, such as code organization. In your README, also describe the contributions of each member on your team. Provide a description or list of the portion(s) of the program that each member contributed to. 

High-Level Design
ProjectPt4.py is the main file. 
When it runs, it handles the user input through a series of if else statements that creates a navigation tree for the user.
ProjectPr4.py is also in charge of creating a connection to the database.
Each operation is contained with its own function, that are contained within files grouped by the type of thing the function affects.
When a user selects an option at the leaf of the navigation tree, it calls the corresponding function.
Each function may take user input, then uses the connection to run the SQL statement, and prints output.
Each function also uses a try except statement to handle errors and rollback.

Contributions:

Hayden
- CLI navigation
- store operations, member/customer info, reports
  
Ian
- Product, discount, and inventory management functions.
- Implemented member and employee reward systems and transaction processing.

Owen
- Member Information and Searching product information
- Comments and clean up
