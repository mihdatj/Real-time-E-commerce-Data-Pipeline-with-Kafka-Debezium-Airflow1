-- disable foreign key
SET FOREIGN_KEY_CHECKS = 0;

-- Load product_category_name_translation
LOAD DATA INFILE '/var/lib/mysql-files/product_category_name_translation.csv'
INTO TABLE product_category_name_translation FIELDS TERMINATED BY ',' enclosed by '"' LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;

-- Load customers
LOAD DATA INFILE '/var/lib/mysql-files/olist_customers_dataset.csv'
INTO TABLE customers FIELDS TERMINATED BY ','  enclosed by '"' LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

-- Load sellers
LOAD DATA INFILE '/var/lib/mysql-files/olist_sellers_dataset.csv'
INTO TABLE sellers FIELDS TERMINATED BY ',' enclosed by '"' LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

-- Load products
LOAD DATA INFILE '/var/lib/mysql-files/olist_products_dataset.csv'
INTO TABLE products
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
  product_id,
  product_category_name,
  @product_name_length,
  @product_description_length,
  @product_photos_qty,
  @product_weight_g,
  @product_length_cm,
  @product_height_cm,
  @product_width_cm
)
SET
  product_name_length = NULLIF(@product_name_length,''),
  product_description_length = NULLIF(@product_description_length,''),
  product_photos_qty = NULLIF(@product_photos_qty,''),
  product_weight_g = NULLIF(@product_weight_g,''),
  product_length_cm = NULLIF(@product_length_cm,''),
  product_height_cm = NULLIF(@product_height_cm,''),
  product_width_cm = NULLIF(@product_width_cm,'');

-- Load orders
LOAD DATA INFILE '/var/lib/mysql-files/olist_orders_dataset.csv'
INTO TABLE orders
CHARACTER SET utf8mb4
FIELDS TERMINATED BY ',' ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
  order_id,
  customer_id,
  order_status,
  @order_purchase_timestamp,
  @order_approved_at,
  @order_delivered_carrier_date,
  @order_delivered_customer_date,
  @order_estimated_delivery_date
)
SET
  order_purchase_timestamp      = NULLIF(@order_purchase_timestamp,''),
  order_approved_at             = NULLIF(@order_approved_at,''),
  order_delivered_carrier_date  = NULLIF(@order_delivered_carrier_date,''),
  order_delivered_customer_date = NULLIF(@order_delivered_customer_date,''),
  order_estimated_delivery_date = NULLIF(@order_estimated_delivery_date,'');

-- Load order_items
LOAD DATA INFILE '/var/lib/mysql-files/olist_order_items_dataset.csv'
INTO TABLE order_items FIELDS TERMINATED BY ',' enclosed by '"' LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

-- Load payments
LOAD DATA INFILE '/var/lib/mysql-files/olist_order_payments_dataset.csv'
INTO TABLE payments FIELDS TERMINATED BY ',' enclosed by '"' LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

-- Load order_reviews
LOAD DATA INFILE '/var/lib/mysql-files/olist_order_reviews_dataset.csv'
INTO TABLE order_reviews
CHARACTER SET utf8mb4
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
ESCAPED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
  review_id,
  order_id,
  @review_score,
  review_comment_title,
  review_comment_message,
  @review_creation_date,
  @review_answer_timestamp
)
SET
  review_score = NULLIF(@review_score,''),
  review_creation_date = NULLIF(@review_creation_date,''),
  review_answer_timestamp = NULLIF(@review_answer_timestamp,'');

-- Load geolocation
LOAD DATA INFILE '/var/lib/mysql-files/olist_geolocation_dataset.csv'
INTO TABLE geolocation FIELDS TERMINATED BY ',' enclosed by '"' LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

-- enable foreign key again
SET FOREIGN_KEY_CHECKS = 1;