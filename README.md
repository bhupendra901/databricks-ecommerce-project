# Databricks Customer Sales ETL Project

## 📌 Project Overview

This project demonstrates an end-to-end ETL
(Extract, Transform, Load) pipeline using
Databricks, PySpark, and Delta Lake.

The project follows the Medallion Architecture:

Bronze → Silver → Gold

The pipeline processes customer, product, and
order datasets to generate business insights.

## 🛠 Technologies Used

- Databricks
- Apache Spark
- PySpark
- Spark SQL
- Delta Lake
- Unity Catalog
- Databricks Workflows
- Python
- GitHub

## 📂 Project Structure

databricks-ecommerce-project/
|
|-- notebooks/
|   |-- 01_bronze_ingestion.py
|   |-- 02_silver_transformation.py
|   |-- 03_gold_analytics.py
|   |-- 04_window_functions.py
|   |-- 05_delta_operations.py
|   |-- README.md
|
|-- README.md

## 📊 Dataset Description

The project uses three datasets:

### Customers
Contains customer information:
- customer_id
- customer_name
- city

### Products
Contains product information:
- product_id
- product_name
- price

### Orders
Contains order information:
- order_id
- customer_id
- product_id
- quantity

## 🏗 Data Architecture

Raw Files
    |
    v
Bronze Layer
    |
    v
Silver Layer
    |
    v
Gold Layer
    |
    v
Business Reporting

## 🥉 Bronze Layer

Notebook: 01_bronze_ingestion

Reads raw files from a Databricks Volume
and stores them as Delta tables.

Tables:
- bronze_customers
- bronze_products
- bronze_orders

## 🥈 Silver Layer

Notebook: 02_silver_transformation

Performs:
- Duplicate removal
- Customer and product joins
- Order amount calculation

Formula:

order_amount = price * quantity

Output table:
- silver_orders

## 🥇 Gold Layer

Notebook: 03_gold_analytics

Generates business reporting tables.

### Revenue by City
- gold_city_sales

### Revenue by Product
- gold_product_sales

These tables support sales analysis
and business reporting.

## 📈 Window Functions

Notebook: 04_window_functions

Uses PySpark
