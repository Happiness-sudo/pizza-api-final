from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Restaurant(db.Model):
    __tablename__ = "restaurant"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    address = db.Column(db.String, nullable=False)

    restaurant_pizzas = db.relationship(
        "RestaurantPizza",
        back_populates="restaurant",
        cascade="all, delete-orphan",
        lazy="joined"
    )

    pizzas = db.relationship(
        "Pizza",
        secondary="restaurant_pizzas",
        back_populates="restaurants",
        viewonly=True
    )

    def to_dict(self, include_restaurant_pizzas=False):
        base = {
            "id": self.id,
            "name": self.name,
            "address": self.address
        }
        if include_restaurant_pizzas:
            base["restaurant_pizzas"] = [rp.to_dict(include_pizza=True, include_restaurant=False) for rp in self.restaurant_pizzas]
        return base


class Pizza(db.Model):
    __tablename__ = "pizzas"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    ingredients = db.Column(db.String, nullable=False)

    restaurant_pizzas = db.relationship(
        "RestaurantPizza",
        back_populates="pizza",
        cascade="all, delete-orphan",
        lazy="joined"
    )

    restaurants = db.relationship(
        "Restaurant",
        secondary="restaurant_pizzas",
        back_populates="pizzas",
        viewonly=True
    )

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "ingredients": self.ingredients
        }


class RestaurantPizza(db.Model):
    __tablename__ = "restaurant_pizzas"

    id = db.Column(db.Integer, primary_key=True)
    price = db.Column(db.Integer, nullable=False)
    pizza_id = db.Column(db.Integer, db.ForeignKey("pizzas.id"), nullable=False)
    restaurant_id = db.Column(db.Integer, db.ForeignKey("restaurant.id"), nullable=False)

    pizza = db.relationship("Pizza", back_populates="restaurant_pizzas", lazy="joined")
    restaurant = db.relationship("Restaurant", back_populates="restaurant_pizzas", lazy="joined")

    def to_dict(self, include_pizza=True, include_restaurant=False):
        data = {
            "id": self.id,
            "pizza_id": self.pizza_id,
            "price": self.price,
            "restaurant_id": self.restaurant_id
        }
        if include_pizza:
            data["pizza"] = self.pizza.to_dict() if self.pizza else None
        if include_restaurant:
            data["restaurant"] = {
                "id": self.restaurant.id,
                "name": self.restaurant.name,
                "address": self.restaurant.address
            } if self.restaurant else None
        return data

    def validate(self):
        errors = []
        if self.price is None:
            errors.append("Price is required")
        else:
            try:
                price_int = int(self.price)
            except (ValueError, TypeError):
                errors.append("Price must be an integer")
            else:
                if price_int < 1 or price_int > 30:
                    errors.append("Price must be between 1 and 30")
        if not self.pizza_id:
            errors.append("pizza_id is required")
        if not self.restaurant_id:
            errors.append("restaurant_id is required")
        return errors