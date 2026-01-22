from server.app import app
from server.models import db, Pizza, Restaurant, RestaurantPizza

def run_seed():
    with app.app_context():
        # WARNING: drop_all() will remove existing data. Remove these lines
        # if you prefer to use migrations only and keep existing data.
        db.drop_all()
        db.create_all()

        # Create pizzas
        p1 = Pizza(name="Emma", ingredients="Dough, Tomato Sauce, Cheese")
        p2 = Pizza(name="Geri", ingredients="Dough, Tomato Sauce, Cheese, Pepperoni")
        p3 = Pizza(name="Melanie", ingredients="Dough, Sauce, Ricotta, Red peppers, Mustard")

        db.session.add_all([p1, p2, p3])
        db.session.commit()

        # Create restaurants
        r1 = Restaurant(name="Karen's Pizza Shack", address="address1")
        r2 = Restaurant(name="Sanjay's Pizza", address="address2")
        r3 = Restaurant(name="Kiki's Pizza", address="address3")

        db.session.add_all([r1, r2, r3])
        db.session.commit()

        # Create RestaurantPizza associations
        rp1 = RestaurantPizza(price=1, pizza_id=p1.id, restaurant_id=r1.id)
        rp2 = RestaurantPizza(price=5, pizza_id=p2.id, restaurant_id=r2.id)
        rp3 = RestaurantPizza(price=8, pizza_id=p3.id, restaurant_id=r3.id)

        db.session.add_all([rp1, rp2, rp3])
        db.session.commit()

        print("Seed complete.")
        print("Restaurants:", [r1.id, r2.id, r3.id])
        print("Pizzas:", [p1.id, p2.id, p3.id])

if __name__ == "__main__":
    run_seed()