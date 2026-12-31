# Shopping Bill Calculator

An interactive Python command-line script that calculates a shopping bill from user input, including tiered discounts and a 5% tax.

## Features
- Prompts for customer name, product name, unit price, and quantity
- Calculates subtotal, discount, taxable amount, 5% tax, and final amount
- Prints a formatted receipt in the terminal

## Discount Tiers
| Subtotal | Discount |
| --- | --- |
| Up to 1000 | 0% |
| Above 1000 to 2999.99 | 10% |
| 3000 to 4999.99 | 15% |
| 5000 to 9999.99 | 20% |
| 10000 and above | 25% |

> **Tax:** A flat **5%** tax is applied to the taxable amount (subtotal minus discount).

## How to Run
Make sure Python 3 is installed, then clone or download this repository and run:

```bash
python shopping_bill.py
```