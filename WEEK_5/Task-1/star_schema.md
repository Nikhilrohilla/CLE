# Week 5 - Task 1: Yellow Taxi Star Schema

## Objective

Design a dimensional star schema for the Yellow Taxi trip dataset with:

- One fact table: `fact_trips`
- Three dimension tables:
  - `dim_date`
  - `dim_zone`
  - `dim_payment`

## Star Schema

```text
                    dim_date
                       |
                       |
                       v
                  fact_trips
                 /     |      \
                /      |       \
               v       v        v
          dim_zone  dim_zone  dim_payment
          (pickup)  (dropoff)
```

The `dim_zone` table is used twice in the fact table because each trip has both a pickup zone and a dropoff zone.

---

## 1. Dimension: dim_date

| Column | Description |
|---|---|
| `date_key` | Primary key for the date dimension |
| `full_date` | Calendar date |
| `year` | Year |
| `month` | Month |
| `day` | Day of month |

Primary Key:

```text
date_key
```

---

## 2. Dimension: dim_zone

| Column | Description |
|---|---|
| `zone_key` | Surrogate primary key |
| `zone_id` | Business identifier for the taxi zone |
| `zone_name` | Taxi zone name |
| `borough` | Borough containing the zone |
| `effective_date` | Date from which this version is valid |
| `expiry_date` | Date until which this version is valid |
| `is_current` | Indicates the current version |

Primary Key:

```text
zone_key
```

The zone dimension uses a surrogate key so that historical versions of a zone can be stored.

This dimension will be used for the SCD Type 2 implementation in Task 3.

---

## 3. Dimension: dim_payment

| Column | Description |
|---|---|
| `payment_key` | Primary key |
| `payment_type` | Payment type identifier |
| `payment_description` | Description of the payment type |

Primary Key:

```text
payment_key
```

---

# 4. Fact: fact_trips

| Column | Description |
|---|---|
| `trip_key` | Primary key for the trip |
| `date_key` | Foreign key to `dim_date` |
| `pickup_zone_key` | Foreign key to `dim_zone` |
| `dropoff_zone_key` | Foreign key to `dim_zone` |
| `payment_key` | Foreign key to `dim_payment` |
| `vendor_id` | Taxi vendor identifier |
| `pickup_datetime` | Trip pickup timestamp |
| `dropoff_datetime` | Trip dropoff timestamp |
| `passenger_count` | Number of passengers |
| `trip_distance` | Trip distance |
| `fare_amount` | Base fare |
| `extra` | Extra charges |
| `mta_tax` | MTA tax |
| `tip_amount` | Tip amount |
| `tolls_amount` | Tolls |
| `improvement_surcharge` | Improvement surcharge |
| `total_amount` | Total trip amount |

Primary Key:

```text
trip_key
```

---

# Relationships

```text
fact_trips.date_key
        ↓
dim_date.date_key

fact_trips.pickup_zone_key
        ↓
dim_zone.zone_key

fact_trips.dropoff_zone_key
        ↓
dim_zone.zone_key

fact_trips.payment_key
        ↓
dim_payment.payment_key
```

## Grain of the Fact Table

The grain of `fact_trips` is:

> **One row represents one taxi trip.**

This means every row in the fact table represents a single Yellow Taxi trip.

## Summary

The star schema contains one central fact table surrounded by three dimension tables.

The fact table stores measurable trip information such as distance, fare, tip, tolls and total amount. The dimension tables provide descriptive information about the date, taxi zone and payment type.

The zone dimension contains historical fields required for the SCD Type 2 implementation in Task 3.
