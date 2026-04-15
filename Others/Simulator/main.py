import logging
from datetime import date
from sqlalchemy import (
    Column, Date, Float, ForeignKey, Integer, String,
    create_engine, CheckConstraint, UniqueConstraint
)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker, joinedload

# ---------------- CONFIG ----------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

Base = declarative_base()

# ---------------- UI HELPERS ----------------

def header(title):
    print("\n" + "=" * 60)
    print(title.upper())
    print("=" * 60)

def subheader(title):
    print("\n" + "-" * 60)
    print(title)
    print("-" * 60)

def table(columns, rows):
    col_widths = [max(len(str(x)) for x in col) for col in zip(columns, *rows)]
    fmt = " ".join(f"{{:<{w}}}" for w in col_widths)

    print(fmt.format(*columns))
    print("-" * sum(col_widths))

    for row in rows:
        print(fmt.format(*row))

def select_from_list(items, label="Choix"):
    for obj in items:
        print(f"[{obj[0]}] {obj[1]}")
    return int(input(f"{label} : "))

# ---------------- MODELS ----------------

class Recipe(Base):
    __tablename__ = "recipes"
    pk_recipe_id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    version = Column(Integer, nullable=False)

    recipe_ingredients = relationship("RecipeIngredient", back_populates="recipe", cascade="all, delete-orphan")
    products = relationship("Product", back_populates="recipe")


class Product(Base):
    __tablename__ = "products"
    pk_product_id = Column(Integer, primary_key=True)
    fk_recipe_id = Column(Integer, ForeignKey("recipes.pk_recipe_id"))

    name = Column(String(255))
    producted_at = Column(Date)
    lot_number = Column(Integer)

    recipe = relationship("Recipe", back_populates="products")
    product_stocks = relationship("ProductStock", back_populates="product")


class Ingredient(Base):
    __tablename__ = "ingredients"
    pk_ingredient_id = Column(Integer, primary_key=True)
    name = Column(String(255))
    unit = Column(String(64))

    stocks = relationship("Stock", back_populates="ingredient")
    recipe_ingredients = relationship("RecipeIngredient", back_populates="ingredient")


class Stock(Base):
    __tablename__ = "stocks"
    pk_stock_id = Column(Integer, primary_key=True)
    fk_ingredient_id = Column(Integer, ForeignKey("ingredients.pk_ingredient_id"))

    lot_number = Column(Integer)
    initial_value = Column(Float)
    current_value = Column(Float)

    __table_args__ = (
        CheckConstraint("current_value >= 0"),
        UniqueConstraint("fk_ingredient_id", "lot_number"),
    )

    ingredient = relationship("Ingredient", back_populates="stocks")
    product_stocks = relationship("ProductStock", back_populates="stock")


class RecipeIngredient(Base):
    __tablename__ = "recipes_ingredients"
    pk_recipe_ingredient_id = Column(Integer, primary_key=True)
    fk_recipe_id = Column(Integer, ForeignKey("recipes.pk_recipe_id"))
    fk_ingredient_id = Column(Integer, ForeignKey("ingredients.pk_ingredient_id"))

    require_value = Column(Float)

    recipe = relationship("Recipe", back_populates="recipe_ingredients")
    ingredient = relationship("Ingredient", back_populates="recipe_ingredients")


class ProductStock(Base):
    __tablename__ = "products_stocks"
    pk_product_stock_id = Column(Integer, primary_key=True)
    fk_product_id = Column(Integer, ForeignKey("products.pk_product_id"))
    fk_stock_id = Column(Integer, ForeignKey("stocks.pk_stock_id"))

    use_value = Column(Float)

    product = relationship("Product", back_populates="product_stocks")
    stock = relationship("Stock", back_populates="product_stocks")

# ---------------- LOGIQUE ----------------

def get_available_stocks(session, ingredient_id):
    return session.query(Stock).filter(
        Stock.fk_ingredient_id == ingredient_id,
        Stock.current_value > 0
    ).order_by(Stock.pk_stock_id).all()

def allocate_stock(stocks, qty):
    result = []
    for s in stocks:
        if qty <= 0:
            break
        take = min(s.current_value, qty)
        result.append((s, take))
        qty -= take
    return result, qty

# ---------------- DISPLAY ----------------

def show_stock(session):
    header("Stock global")

    ingredients = session.query(Ingredient).options(
        joinedload(Ingredient.stocks)
    ).all()

    for ing in ingredients:
        subheader(f"{ing.name} ({ing.unit})")

        rows = []
        total = 0

        for s in ing.stocks:
            rows.append((s.lot_number, round(s.current_value, 2)))
            total += s.current_value

        table(["Lot", "Restant"], rows)
        print(f"Total : {round(total,2)}")

def show_lots(session):
    header("Lots")

    stocks = session.query(Stock).options(
        joinedload(Stock.ingredient)
    ).order_by(Stock.fk_ingredient_id, Stock.lot_number).all()

    current = None
    rows = []

    for s in stocks:
        if s.ingredient.name != current:
            if rows:
                table(["Lot","Initial","Restant","Etat"], rows)
                rows = []

            current = s.ingredient.name
            subheader(f"{current} ({s.ingredient.unit})")

        etat = "VIDE" if s.current_value == 0 else "OK"
        rows.append((s.lot_number, s.initial_value, s.current_value, etat))

    if rows:
        table(["Lot","Initial","Restant","Etat"], rows)

def show_products(session):
    header("Produits")

    rows = [
        (p.name, p.lot_number, p.producted_at)
        for p in session.query(Product)
    ]

    table(["Nom","Lot","Date"], rows)

def show_traceability(session):
    header("Traçabilité")

    products = session.query(Product).options(
        joinedload(Product.product_stocks)
        .joinedload(ProductStock.stock)
        .joinedload(Stock.ingredient)
    ).all()

    for p in products:
        subheader(f"{p.name} | Lot {p.lot_number}")

        rows = [
            (ps.use_value, ps.stock.ingredient.unit,
             ps.stock.ingredient.name, ps.stock.lot_number)
            for ps in p.product_stocks
        ]

        table(["Qté","Unité","Ingrédient","Lot"], rows)

# ---------------- ACTIONS ----------------

def create_ingredient(session):
    session.add(Ingredient(
        name=input("Nom : "),
        unit=input("Unité : ")
    ))
    session.commit()

def create_recipe(session):
    r = Recipe(
        name=input("Nom : "),
        version=int(input("Version : "))
    )
    session.add(r)
    session.flush()

    ingredients = [(i.pk_ingredient_id, i.name) for i in session.query(Ingredient)]

    while True:
        val = input("Ajouter ingrédient (id / f) : ")
        if val == "f":
            break

        qty = float(input("Quantité : "))

        session.add(RecipeIngredient(
            fk_recipe_id=r.pk_recipe_id,
            fk_ingredient_id=int(val),
            require_value=qty
        ))

    session.commit()

def add_stock(session):
    ingredients = [(i.pk_ingredient_id, i.name) for i in session.query(Ingredient)]
    ing_id = select_from_list(ingredients, "ID ingrédient")

    lot = int(input("Lot : "))
    qty = float(input("Quantité : "))

    session.add(Stock(
        fk_ingredient_id=ing_id,
        lot_number=lot,
        initial_value=qty,
        current_value=qty
    ))
    session.commit()

def run_production(session):
    header("Production")

    recipes = [(r.pk_recipe_id, r.name) for r in session.query(Recipe)]
    r_id = select_from_list(recipes, "ID recette")

    recipe = session.get(Recipe, r_id)
    if not recipe:
        print("Erreur")
        return

    selections = []

    for req in recipe.recipe_ingredients:
        stocks = get_available_stocks(session, req.fk_ingredient_id)

        if sum(s.current_value for s in stocks) < req.require_value:
            print("Stock insuffisant")
            return

        sel, _ = allocate_stock(stocks, req.require_value)
        selections.extend(sel)

    lot = int(input("Lot produit : "))

    with session.begin():
        prod = Product(
            fk_recipe_id=r_id,
            name=f"Fini: {recipe.name}",
            producted_at=date.today(),
            lot_number=lot
        )
        session.add(prod)
        session.flush()

        for s, q in selections:
            s.current_value -= q
            session.add(ProductStock(
                fk_product_id=prod.pk_product_id,
                fk_stock_id=s.pk_stock_id,
                use_value=q
            ))

    print("Production OK")

# ---------------- MENU ----------------

def menu():
    header("Gestion production")
    print("1. Ingrédient")
    print("2. Recette")
    print("3. Stock")
    print("4. Production")
    print("5. Stock global")
    print("6. Lots")
    print("7. Produits")
    print("8. Traçabilité")
    print("q. Quitter")

# ---------------- MAIN ----------------

def main():
    engine = create_engine("mysql+pymysql://Python:Python123@localhost:3306/Pulpe_Fruit")
    Base.metadata.create_all(engine)

    Session = sessionmaker(bind=engine)
    session = Session()

    while True:
        menu()
        c = input("Choix : ").lower()

        if c == "1": create_ingredient(session)
        elif c == "2": create_recipe(session)
        elif c == "3": add_stock(session)
        elif c == "4": run_production(session)
        elif c == "5": show_stock(session)
        elif c == "6": show_lots(session)
        elif c == "7": show_products(session)
        elif c == "8": show_traceability(session)
        elif c == "q": break

    session.close()

if __name__ == "__main__":
    main()