from datetime import date

start_date = date(2026, 1, 1)
end_date = date(2026, 12, 31)

#Subtract dates
duration = end_date - start_date
print(duration.days) #Output: 364