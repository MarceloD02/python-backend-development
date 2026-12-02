
# Exercise 01: Support Ticket Estimated Hours

## 1. Business Scenario

Northstar Technology Services receives a support
ticket from a customer named Robert.

The company needs to calculate how many estimated
hours remain to resolve the customer's issue.

## 2. Business Requirements

The application receives the following information:

- Ticket ID: 3058
- Customer name: Robert
- Estimated hours: 4.5
- Hours already spent: 1.5

## 3. Technical Approach

The incoming estimated hours and hours already
spent are initially represented as strings.

Before performing mathematical calculations,
we convert these values into floating-point
numbers using Python's float() function.

The ticket ID and customer name remain strings
because they represent identifiers and text,
rather than numerical quantities.

## 4. Calculation

Remaining estimated hours = Estimated hours
- Hours already spent

4.5 - 1.5 = 3.0 hours

## 5. Expected Result

The application displays a support ticket report
containing the customer information and the
remaining estimated resolution time.

## 6. Concepts Practiced

- Variables
- Strings
- Floating-point numbers
- Type conversion
- Arithmetic operations
- print()
- f-strings

## 7. What I Learned

I learned how to convert incoming string values
into floating-point numbers before performing
mathematical calculations.

I also learned that choosing an appropriate
data type depends on what the information
represents.
