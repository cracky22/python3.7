monthly_revenues = [
1000,
2000,
3000,
2500,
1500,
800,
2200,
2600,
3000,
2100,
2000,
1800
]

total = sum(monthly_revenues)
total_best_month = 0
total_count_best_month = 0

for revenue in monthly_revenues:
    if revenue >= 2000:
        total_best_month += revenue
        total_count_best_month += 1
print()
print("Monatsabrechnung")
print()
print(f"Totale Einnahmen: {total}€, totales vom besten Monat ({total_count_best_month}): {total_best_month}€")