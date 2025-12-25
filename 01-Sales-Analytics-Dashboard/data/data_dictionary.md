# Data Dictionary - Sales Analytics

## Customers Table
| Column | Type | Description |
|--------|------|-------------|
| customer_id | INT | Unique identifier for customer |
| name | VARCHAR | Customer full name |
| region | VARCHAR | Geographic region (North, South, East, West) |
| segment | VARCHAR | Consumer, Corporate, or Home Office |

## Products Table
| Column | Type | Description |
|--------|------|-------------|
| product_id | INT | Unique identifier for product |
| name | VARCHAR | Product name |
| category | VARCHAR | Technology, Furniture, or Office Supplies |
| price | DECIMAL | Unit price of the product |

## Sales Orders Table
| Column | Type | Description |
|--------|------|-------------|
| order_id | INT | Unique identifier for order |
| customer_id | INT | FK to Customers table |
| product_id | INT | FK to Products table |
| date | DATE | Date of transaction |
| quantity | INT | Number of units sold |
| total_amount | DECIMAL | Total revenue (price * quantity) |
