# Online Retail Customer Segmentation and Recommendation System

## Project Overview
This project involves analyzing an online retail transaction dataset to understand customer behavior, segment customers using RFM (Recency, Frequency, Monetary) analysis, and build a basic item-based collaborative filtering recommendation system.

## Dataset
The dataset used is `online_retail_II.xlsx` from the UCI Machine Learning Repository. It contains transactional data for a UK-based online retail store.

**Key Columns:**
- `InvoiceNo`: 6-digit unique identifier for each transaction. 'c' indicates a cancellation.
- `StockCode`: 5-digit unique integral number assigned to each distinct product.
- `Description`: Product name.
- `Quantity`: Number of units of each product per transaction.
- `InvoiceDate`: Date and time when the transaction was generated.
- `UnitPrice`: Price of the product per unit in British Pounds (£).
- `CustomerID`: 5-digit unique identifier for each customer.
- `Country`: Country where the customer resides.

## Methodology
1.  **Data Loading & Initial Exploration**: Loaded data from `online_retail_II.xlsx` (specifically 'Year 2009-2010' sheet) into a Pandas DataFrame. Performed initial `head()` and `info()` checks.
2.  **Data Cleaning & Preprocessing**:
    -   Identified and handled missing values in 'Description' and 'Customer ID' by dropping rows.
    -   Converted 'Customer ID' to integer type.
    -   Removed duplicate entries.
    -   Ensured positive values for 'Quantity' and 'Price' by filtering out non-positive entries.
    -   Handled outliers in 'Quantity' and 'Price' by capping them at the 99th percentile to mitigate the impact of extreme values.
3.  **Exploratory Data Analysis (EDA)**:
    -   Analyzed the number of customers per nation.
    -   Examined invoice generation and active customers per month in 2010.
    -   Identified top-selling products by quantity.

## RFM Analysis
RFM analysis was performed to segment customers based on their purchasing behavior:
-   **Recency (R)**   : Days since the last purchase.
-   **Frequency (F)** : Number of unique purchases.
-   **Monetary (M)**  : Total spending.

### Steps:
1.  Calculated 'TotalPrice' (Quantity * Price) for each transaction.
2.  Computed Recency, Frequency, and Monetary values for each customer.
3.  Visualized the distribution of R, F, and M using histograms.
4.  **Clustering**: Applied K-Means clustering after standardizing RFM features using `StandardScaler`.
    -   The optimal number of clusters (`k=4`) was determined using the Elbow Method and Silhouette Score.
5.  **Cluster Interpretation**: Identified four customer segments:
    -   **Best Customers (Cluster 1)**: Very low recency, extremely high frequency, very high monetary value.
    -   **High-Value Customers (Cluster 2)**: Fairly recent purchases, high frequency, significant spenders.
    -   **Regular Customers (Cluster 0)**: Moderate recency, low to moderate frequency, decent spending.
    -   **At-Risk Customers (Cluster 3)**: Very old purchases, infrequent, and low spending.

## Recommendation System (Item-Based Collaborative Filtering)
An item-based collaborative filtering system was built to recommend products.

### Steps:
1.  **Customer-Product Matrix**: Created a pivot table with 'Customer ID' as index, 'Description' as columns, and 'Quantity' as values, filling NaN with 0.
2.  **Item Similarity**: Calculated cosine similarity between products based on the customer-product matrix.
3.  **Recommendation Function**: Developed a `recommend` function that takes a product description and an optional limit to return similar products with their similarity scores.

### Example:
-   Recommending items similar to "DOORMAT UNION JACK GUNS AND ROSES" showed highly similar products like "CLASSIC DIAMANTE EARRINGS JET" and "DOOR MAT UNION JACK GUNS AND ROSES".

```