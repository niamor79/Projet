-- -------------------------------------------------- --
-- Suppression des anciennes tables si elles existent --
-- -------------------------------------------------- --
DROP TABLE IF EXISTS products_stocks;
DROP TABLE IF EXISTS recipes_ingredients;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS stocks;
DROP TABLE IF EXISTS recipes;
DROP TABLE IF EXISTS ingredients;

-- ------------------------------ --
-- Création des nouvelles tables  --
-- ------------------------------ --

CREATE TABLE recipes (
    pk_recipe_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    version INT NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE products (
    pk_product_id INT AUTO_INCREMENT PRIMARY KEY,
    fk_recipe_id INT NOT NULL,
    name VARCHAR(255) NOT NULL,
    producted_at DATE NOT NULL,
    finished_at DATE,
    expires_at DATE,
    lot_number INT,
    amount_produce INT,
    net_weight FLOAT,
    CONSTRAINT k_recipes_to_products FOREIGN KEY (fk_recipe_id) REFERENCES recipes(pk_recipe_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE ingredients (
    pk_ingredient_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    unit VARCHAR(64) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE stocks (
    pk_stock_id INT AUTO_INCREMENT PRIMARY KEY,
    fk_ingredient_id INT NOT NULL,
    lot_number INT NOT NULL,
    initial_value FLOAT NOT NULL,
    current_value FLOAT NOT NULL,
    CONSTRAINT k_ingredients_to_stocks FOREIGN KEY (fk_ingredient_id) REFERENCES ingredients(pk_ingredient_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE recipes_ingredients (
    pk_recipe_ingredient_id INT AUTO_INCREMENT PRIMARY KEY,
    fk_recipe_id INT NOT NULL,
    fk_ingredient_id INT NOT NULL,
    require_value INT NOT NULL,
    CONSTRAINT k_recipes_to_recipes_ingredients FOREIGN KEY (fk_recipe_id) REFERENCES recipes(pk_recipe_id),
    CONSTRAINT k_ingredients_to_recipes_ingredients FOREIGN KEY (fk_ingredient_id) REFERENCES ingredients(pk_ingredient_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE products_stocks (
    pk_product_stock_id INT AUTO_INCREMENT PRIMARY KEY,
    fk_product_id INT NOT NULL,
    fk_stock_id INT NOT NULL,
    use_value FLOAT NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ------------------------------------ --
-- Création des ingredient de référence --
-- ------------------------------------ --
INSERT INTO ingredients (name, unit)
VALUES
    ('Papaye', 'Kg'),
    ('Fraise', 'Kg');

-- ---------------------- --
-- Création d'une recette --
-- ---------------------- --
INSERT INTO recipes (name, version)
VALUES
    ('Confiture Papaye', 1),
    ('Confiture Fraise', 1);

-- --------------------------------------- --
-- Ajouts d'ingredient requis à la recette --
-- --------------------------------------- --
INSERT INTO recipes_ingredients (fk_recipe_id, fk_ingredient_id, require_value)
SELECT recipes.pk_recipe_id, ingredients.pk_ingredient_id, 1
FROM recipes, ingredients
WHERE recipes.name = 'Confiture Papaye'
AND ingredients.name = 'Fraise';

-- Exemple : insérer la recette Confiture Fraise avec l'ingrédient Fraise
-- INSERT INTO recipes_ingredients (fk_recipe_id, fk_ingredient_id, require_value)
-- VALUES (
--     (SELECT pk_recipe_id FROM recipes WHERE name = 'Confiture Fraise' AND version = 1),
--     (SELECT pk_ingredient_id FROM ingredients WHERE name = 'Fraise'),
--     1
-- );