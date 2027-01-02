# KPI Definitions

## Project: Amazon India E-commerce Sales & Operations Analytics

### 1. Sales Performance KPIs

| KPI | Formula |
|---|---|
| Total Recorded Sales | SUM(Eligible Amount) |
| Total Orders | COUNT(DISTINCT Order ID) |
| Total Units Ordered | SUM(Qty) |
| Average Order Value | Total Recorded Sales / Eligible Orders |
| Monthly Sales | SUM(Eligible Amount) grouped by month |
| MoM Sales Growth (%) | ((Current Month Sales - Previous Month Sales) / Previous Month Sales) × 100 |

### 2. Product Performance KPIs

| KPI | Formula |
|---|---|
| Sales by Category | SUM(Eligible Amount) grouped by Category |
| Quantity by Category | SUM(Qty) grouped by Category |
| Product Sales | SUM(Eligible Amount) grouped by SKU |
| Top Products by Quantity | SUM(Qty) grouped by SKU |
| Size-wise Quantity | SUM(Qty) grouped by Size |

### 3. Order Status KPIs

| KPI | Formula |
|---|---|
| Cancelled Orders | COUNT(DISTINCT Order ID) classified as cancelled |
| Cancellation Rate (%) | (Cancelled Orders / Eligible Orders) × 100 |
| Order Status Distribution | COUNT(DISTINCT Order ID) grouped by Status |

### 4. Fulfilment and Shipping KPIs

| KPI | Formula |
|---|---|
| Orders by Fulfilment | COUNT(DISTINCT Order ID) grouped by Fulfilment |
| Fulfilment-wise Sales | SUM(Eligible Amount) grouped by Fulfilment |
| Courier Status Distribution | COUNT(DISTINCT Order ID) grouped by Courier Status |
| Shipping Service Level | COUNT(DISTINCT Order ID) grouped by ship-service-level |

### 5. Geographical KPIs

| KPI | Formula |
|---|---|
| State-wise Sales | SUM(Eligible Amount) grouped by ship-state |
| State-wise Orders | COUNT(DISTINCT Order ID) grouped by ship-state |
| City-wise Orders | COUNT(DISTINCT Order ID) grouped by ship-city |

### 6. B2B KPIs

| KPI | Formula |
|---|---|
| B2B Orders | COUNT(DISTINCT Order ID) where B2B = TRUE |
| B2B Order Percentage | (B2B Orders / Eligible Orders) × 100 |
| B2B vs Non-B2B Sales | SUM(Eligible Amount) grouped by B2B |

### 7. Calculation Rules
- Use distinct Order IDs for order-level counts.
- Define eligible orders and sales records before calculating KPIs.
- Investigate repeated Order IDs to avoid double-counting.
- Exclude invalid records only using documented rules.
- Use consistent definitions across Python, SQL and Power BI.
- Calculate AOV only after validating order-level sales aggregation.
- Calculate cancellation rate only after defining the eligible-order denominator.

**Note:** Profit, customer retention, payment and delivery-time KPIs are excluded because the required data is unavailable.