import os
from flask import Flask, request, jsonify
from flask_migrate import Migrate
from flask_cors import CORS
from models import db, User, Character, Planet, Favorite, Vehicle, TipoEnum

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:////tmp/test.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
Migrate(app, db)
CORS(app)

# GET

@app.route('/character', methods=['GET'])
def get_characters():
    all_characters = Character.query.all()
    return jsonify([c.serialize() for c in all_characters]), 200

@app.route('/planet', methods=['GET'])
def get_planets():
    all_planets = Planet.query.all()
    return jsonify([p.serialize() for p in all_planets]), 200

@app.route('/vehicle', methods=['GET'])
def get_vehicles():
    all_vehicles = Vehicle.query.all()
    return jsonify([v.serialize() for v in all_vehicles]), 200

@app.route('/user', methods=['GET'])
def get_users():
    all_users = User.query.all()
    return jsonify([u.serialize() for u in all_users]), 200

@app.route('/user/favorites', methods=['GET'])
def get_favorites():
    user_id = request.args.get('user_id')
    user_favs = Favorite.query.filter_by(user_id=user_id).all()
    return jsonify([f.serialize() for f in user_favs]), 200

# POST 

@app.route('/favorite/planet/<int:planet_id>', methods=['POST'])
def add_fav_planet(planet_id):
    user_id = request.args.get('user_id')
    nuevo_fav = Favorite(user_id=user_id, planet_id=planet_id, tipo=TipoEnum.PLANET)
    db.session.add(nuevo_fav)
    db.session.commit()
    return jsonify(nuevo_fav.serialize()), 200

@app.route('/favorite/character/<int:character_id>', methods=['POST'])
def add_fav_character(character_id):
    user_id = request.args.get('user_id')
    nuevo_fav = Favorite(user_id=user_id, character_id=character_id, tipo=TipoEnum.CHARACTER)
    db.session.add(nuevo_fav)
    db.session.commit()
    return jsonify(nuevo_fav.serialize()), 200

@app.route('/favorite/vehicle/<int:vehicle_id>', methods=['POST'])
def add_fav_vehicle(vehicle_id):
    user_id = request.args.get('user_id')
    nuevo_fav = Favorite(user_id=user_id, vehicle_id=vehicle_id, tipo=TipoEnum.VEHICLE)
    db.session.add(nuevo_fav)
    db.session.commit()
    return jsonify(nuevo_fav.serialize()), 200

# DELETE 

@app.route('/favorite/planet/<int:planet_id>', methods=['DELETE'])
def del_fav_planet(planet_id):
    user_id = request.args.get('user_id')
    fav = Favorite.query.filter_by(user_id=user_id, planet_id=planet_id).first()
    if not fav:
        return "Error", 400
    db.session.delete(fav)
    db.session.commit()
    return jsonify({"msg": "Deleted"}), 200

@app.route('/favorite/character/<int:character_id>', methods=['DELETE'])
def del_fav_character(character_id):
    user_id = request.args.get('user_id')
    fav = Favorite.query.filter_by(user_id=user_id, character_id=character_id).first()
    if not fav:
        return "Error", 400
    db.session.delete(fav)
    db.session.commit()
    return jsonify({"msg": "Deleted"}), 200

@app.route('/favorite/vehicle/<int:vehicle_id>', methods=['DELETE'])
def del_fav_vehicle(vehicle_id):
    user_id = request.args.get('user_id')
    fav = Favorite.query.filter_by(user_id=user_id, vehicle_id=vehicle_id).first()
    if not fav:
        return "Error", 400
    db.session.delete(fav)
    db.session.commit()
    return jsonify({"msg": "Deleted"}), 200

if __name__ == '__main__':
    PORT = int(os.environ.get('PORT', 3000))
    app.run(host='0.0.0.0', port=PORT, debug=True)