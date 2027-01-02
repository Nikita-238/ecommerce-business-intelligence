# Data Dictionary

## Project: Amazon India E-commerce Sales & Operations Analytics

### 1. Dataset Overview
The dataset contains historical Amazon India order and sales information, including product details, order status, fulfilment, sales amount and shipping location.

### 2. Column Definitions

| Column | Description | Data Type |
|---|---|---|
| index | Original row index | Integer |
| Order ID | Order identifier | String |
| Date | Order date | Date |
| Status | Order status | String |
| Fulfilment | Fulfilment method | String |
| Sales Channel | Sales platform | String |
| ship-service-level | Shipping service level | String |
| Style | Product style identifier | String |
| SKU | Stock Keeping Unit | String |
| Category | Product category | String |
| Size | Product size | String |
| ASIN | Amazon product identifier | String |
| Courier Status | Courier status | String |
| Qty | Ordered quantity | Integer |
| currency | Sales currency | String |
| Amount | Recorded sales amount | Decimal |
| ship-city | Shipping city | String |
| ship-state | Shipping state | String |
| ship-postal-code | Shipping postal code | String |
| ship-country | Shipping country | String |
| promotion-ids | Promotion identifiers | String |
| B2B | Business-to-business indicator | Boolean |
| fulfilled-by | Fulfilment partner | String |
| Unnamed: 22 | Unnamed export column | Unknown |

*Data types are expected types; confirm them during data cleaning.*

### 3. Data Cleaning Requirements
- Remove irrelevant columns such as `index` and `Unnamed: 22` only after inspection.
- Handle missing values appropriately.
- Identify completely duplicated records.
- Investigate repeated Order IDs without automatically deleting them.
- Convert Date, Qty and Amount into appropriate data types.
- Standardise categorical values such as Status, Category and Fulfilment.
- Preserve SKU, ASIN and postal codes as strings.
- Validate currency and negative or zero amounts.

### 4. Data Granularity
The dataset may contain multiple product rows for one Order ID.

Therefore:
- Use distinct Order IDs for order counts.
- Validate repeated Order IDs before calculating order-level KPIs.
- Avoid double-counting sales amounts.
- Check whether order statuses are consistent across rows belonging to the same order.

### 5. Dataset Limitations
The dataset does not provide reliable customer identifiers, product costs, payment methods, actual delivery timestamps or inventory quantities. These limitations must be considered during analysis.