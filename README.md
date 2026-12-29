# Amazon Sales Analysis

## Project Overview

This project focuses on analysing Amazon sales data using Python. The main objective is to understand sales performance, customer ordering patterns, product categories, geographical distribution and order fulfilment.

The project uses Pandas for data analysis and Matplotlib and Seaborn for data visualisation.
## Dataset Description

The dataset contains Amazon sales transaction records.

It includes information about:
- Order ID
- Order Date
- Order Status
- Product Category
- Product Size
- Order Amount
- Fulfilment Method
- Shipping State and City
- Courier Status
## Tools and Technologies

- Python – Programming language
- Pandas – Data manipulation and analysis
- NumPy – Numerical operations
- Matplotlib – Data visualisation
- Seaborn – Statistical visualisation
- VS Code – Development environment
## Data Cleaning

The following data-cleaning steps were performed:

- Checked missing values in the dataset.
- Analysed duplicate records.
- Checked inconsistent categorical values.
- Standardised inconsistent state names.
- Converted the Date column into datetime format.
- Examined missing values before deciding how to handle them.
## Exploratory Data Analysis (EDA)

The following analyses were performed:

- Analysed order status distribution.
- Examined product category and size distribution.
- Calculated average and total sales by category.
- Compared Amazon and Merchant fulfilment.
- Analysed monthly and daily sales trends.
- Examined state-wise and city-wise order distribution.
- Calculated state-wise revenue contribution.
- Analysed average order value across states.
- Investigated cancellation rates.

## Key Business Insights

- Identified the highest-revenue product category.
- Identified the top-performing states and cities.
- Analysed monthly revenue fluctuations.
- Calculated the overall order cancellation rate.
- Compared cancellation rates between Amazon and Merchant fulfilment.
- Identified categories with higher average order values.
- Examined daily order trends to understand demand patterns.
- Analysed geographical differences in average order value.
## Conclusion

This project helped me understand how Python can be used to analyse real-world sales data.

Through data cleaning, exploratory data analysis and visualisation, I explored sales trends, product performance, order behaviour and geographical distribution.

The analysis provided useful insights into sales performance and customer ordering patterns.
## Key Findings

1. **Top Product Category:** Set generated the highest revenue of approximately ₹3.92 crore.

2. **Top Performing State:** Maharashtra generated the highest revenue of approximately ₹1.33 crore.

3. **Top Performing City:** Bengaluru recorded the highest number of unique orders (10,457).

4. **Best Revenue Month:** April generated the highest monthly revenue of approximately ₹2.88 crore.

5. **Order Cancellation:** Approximately 14.21% of dataset records had a cancelled status.

6. **Average Category Amount:** Set recorded the highest average amount of approximately ₹833.39.
## Data Visualisations

### 1. Category-wise Revenue

![Category Revenue](charts/category_revenue.png)

### 2. Top 10 Cities by Orders

![City Orders](charts/city_orders.png)

### 3. Daily Unique Orders

![Daily Orders](charts/daily_orders.png)

### 4. Order Status Distribution

![Order Status](charts/order_status.png)