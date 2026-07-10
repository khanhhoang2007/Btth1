from sqlalchemy.orm import Session
from app.models.product import Product


def get_all_products(db: Session):
    return db.query(Product).all()


def get_product_by_id(db: Session, product_id: int):
    return db.query(Product).filter(Product.id == product_id).first()


def create_product(db: Session, product):
    new_product = Product(name=product.name, price=product.price)

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


def update_product(db: Session, old_product, new_product):
    old_product.name = new_product.name
    old_product.price = new_product.price

    db.commit()
    db.refresh(old_product)

    return old_product


def delete_product(db: Session, product):
    db.delete(product)
    db.commit()
