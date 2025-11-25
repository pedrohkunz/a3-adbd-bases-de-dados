CREATE SEQUENCE suppliers_supplier_id_seq;

CREATE TABLE suppliers (
    supplier_id INTEGER NOT NULL DEFAULT nextval('suppliers_supplier_id_seq'),
    internal_supplier_id VARCHAR NOT NULL,
    CONSTRAINT suppliers_pk PRIMARY KEY (supplier_id)
);

ALTER TABLE suppliers
ADD CONSTRAINT suppliers_internal_supplier_id_uk UNIQUE (internal_supplier_id);

ALTER SEQUENCE suppliers_supplier_id_seq OWNED BY suppliers.supplier_id;

CREATE SEQUENCE categories_category_id_seq;

CREATE TABLE categories (
    category_id INTEGER NOT NULL DEFAULT nextval('categories_category_id_seq'),
    name VARCHAR NOT NULL,
    CONSTRAINT categories_pk PRIMARY KEY (category_id)
);

ALTER TABLE categories
ADD CONSTRAINT categories_name_uk UNIQUE (name);

ALTER SEQUENCE categories_category_id_seq OWNED BY categories.category_id;

CREATE SEQUENCE products_product_id_seq;

CREATE TABLE products (
    product_id INTEGER NOT NULL DEFAULT nextval('products_product_id_seq'),
    internal_product_id VARCHAR NOT NULL,
    product_name VARCHAR NOT NULL,
    category_id INTEGER NOT NULL,
    supplier_id INTEGER NOT NULL,
    price NUMERIC NOT NULL,
    discount NUMERIC,
    tax_rate NUMERIC,
    stock_level INTEGER NOT NULL,
    shipping_cost NUMERIC NOT NULL,
    shipping_method VARCHAR NOT NULL,
    return_rate NUMERIC,
    seasonality VARCHAR NOT NULL,
    popularity_index NUMERIC,
    customer_age_group VARCHAR NOT NULL,
    customer_location VARCHAR NOT NULL,
    customer_gender VARCHAR NOT NULL,
    CONSTRAINT products_pk PRIMARY KEY (product_id)
);

ALTER SEQUENCE products_product_id_seq OWNED BY products.product_id;

ALTER TABLE products ADD CONSTRAINT suppliers_products_fk
FOREIGN KEY (supplier_id)
REFERENCES suppliers (supplier_id)
ON DELETE NO ACTION
ON UPDATE NO ACTION
NOT DEFERRABLE;

ALTER TABLE products ADD CONSTRAINT categories_products_fk
FOREIGN KEY (category_id)
REFERENCES categories (category_id)
ON DELETE NO ACTION
ON UPDATE NO ACTION
NOT DEFERRABLE;

ALTER TABLE products 
ADD CONSTRAINT products_internal_product_id_key UNIQUE (internal_product_id);