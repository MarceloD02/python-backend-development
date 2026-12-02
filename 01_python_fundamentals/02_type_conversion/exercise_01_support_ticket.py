# Northstar Technology Services
# Exercise: Calculate remaining estimated support hours

ticket_id = "3058"
customer_name = "Robert"
estimated_hours = "4.5"
hours_already_spent = "1.5"

# Convert incoming numerical values into floats
estimated_hours_float = float(estimated_hours)
hours_spent_float = float(hours_already_spent)

# Calculate remaining estimated hours
remaining_estimated_hours = (
    estimated_hours_float - hours_spent_float
)

# Display support ticket information
print("--------------------------------")
print("SUPPORT TICKET REPORT")
print("--------------------------------")
print(f"Ticket ID: {ticket_id}")
print(f"Customer: {customer_name}")
print(f"Estimated hours: {estimated_hours_float}")
print(f"Hours already spent: {hours_spent_float}")
print(f"Remaining estimated hours: {remaining_estimated_hours}")
print("--------------------------------")
