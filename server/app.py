import os
from flask import Flask, request, jsonify
from flask_migrate import Migrate

from server.config import Config
from server.models import db, Restaurant, Pizza, RestaurantPizza

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    Migrate(app, db)

    # Routes
    @app.route("/restaurants", methods=["GET"])
    def get_restaurants():
        restaurants = Restaurant.query.all()
        result = [r.to_dict() for r in restaurants]
        return jsonify(result), 200

    @app.route("/restaurants/<int:id>", methods=["GET"])
    def get_restaurant(id):
        restaurant = Restaurant.query.get(id)
        if not restaurant:
            return jsonify({"error": "Restaurant not found"}), 404
        return jsonify(restaurant.to_dict(include_restaurant_pizzas=True)), 200

    @app.route("/restaurants/<int:id>", methods=["DELETE"])
    def delete_restaurant(id):
        restaurant = Restaurant.query.get(id)
        if not restaurant:
            return jsonify({"error": "Restaurant not found"}), 404
        db.session.delete(restaurant)
        db.session.commit()
        return "", 204

    @app.route("/pizzas", methods=["GET"])
    def get_pizzas():
        pizzas = Pizza.query.all()
        return jsonify([p.to_dict() for p in pizzas]), 200

    @app.route("/restaurant_pizzas", methods=["POST"])
    def create_restaurant_pizza():
        data = request.get_json() or {}
        price = data.get("price")
        pizza_id = data.get("pizza_id")
        restaurant_id = data.get("restaurant_id")

        pizza = Pizza.query.get(pizza_id) if pizza_id is not None else None
        restaurant = Restaurant.query.get(restaurant_id) if restaurant_id is not None else None

        errors = []
        if not pizza:
            errors.append("pizza must exist")
        if not restaurant:
            errors.append("restaurant must exist")

        rp = RestaurantPizza(price=price, pizza_id=pizza_id, restaurant_id=restaurant_id)
        errors.extend(rp.validate())

        if errors:
            return jsonify({"errors": errors}), 400

        db.session.add(rp)
        db.session.commit()
        db.session.refresh(rp)
        return jsonify(rp.to_dict(include_pizza=True, include_restaurant=True)), 201

    return app

# Export a module-level app variable so CLI and seed import will work:
app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5555))
    app.run(host="0.0.0.0", port=port, debug=True)