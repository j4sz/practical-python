# pcost.py
import report

def portfolio_cost(filename):
    total_cost = 0.0
    portfolio = report.read_portfolio(filename)
    for line in portfolio:
        total_cost += line['shares'] * line['price']
    return total_cost

# Exercise 1.27
