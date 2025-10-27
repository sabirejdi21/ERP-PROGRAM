from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///prod_management.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = os.urandom(24)
db = SQLAlchemy(app)

class RawMaterialReception(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    reception_date = db.Column(db.Date, nullable=False)
    product = db.Column(db.String(100), nullable=False)
    quantity = db.Column(db.Float, nullable=False)
    supplier = db.Column(db.String(100), nullable=False)
    lot_number = db.Column(db.String(100), nullable=False)
    internal_lot_number = db.Column(db.String(100), nullable=False)
    dlc = db.Column(db.Date, nullable=False)
    transport_mode = db.Column(db.String(100), nullable=False)
    packaging_material = db.Column(db.String(100), nullable=False)
    general_aspect = db.Column(db.String(100), nullable=False)
    foreign_bodies = db.Column(db.String(100), nullable=False)
    quality_controller_visa = db.Column(db.String(100), nullable=False)
    corrective_action = db.Column(db.String(200), nullable=True)

class ProductionTracking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sheet_number = db.Column(db.String(100), nullable=False)
    date = db.Column(db.Date, nullable=False)
    lot_number = db.Column(db.String(100), nullable=False)
    preparation_number = db.Column(db.String(100), nullable=False)
    ingredients = db.Column(db.Text, nullable=False)
    preparation = db.Column(db.Text, nullable=False)
    production_visa = db.Column(db.String(100), nullable=False)
    quality_visa = db.Column(db.String(100), nullable=False)

@app.route('/')
def index():
    return redirect(url_for('reception'))

@app.route('/reception', methods=['GET', 'POST'])
def reception():
    if request.method == 'POST':
        new_reception = RawMaterialReception(
            reception_date=datetime.strptime(request.form['reception_date'], '%Y-%m-%d').date(),
            product=request.form['product'],
            quantity=float(request.form['quantity']),
            supplier=request.form['supplier'],
            lot_number=request.form['lot_number'],
            internal_lot_number=request.form['internal_lot_number'],
            dlc=datetime.strptime(request.form['dlc'], '%Y-%m-%d').date(),
            transport_mode=request.form['transport_mode'],
            packaging_material=request.form['packaging_material'],
            general_aspect=request.form['general_aspect'],
            foreign_bodies=request.form['foreign_bodies'],
            quality_controller_visa=request.form['quality_controller_visa'],
            corrective_action=request.form['corrective_action']
        )
        db.session.add(new_reception)
        db.session.commit()
        return redirect(url_for('reception_list'))
    return render_template('reception.html')

@app.route('/reception_list')
def reception_list():
    receptions = RawMaterialReception.query.all()
    return render_template('reception_list.html', receptions=receptions)

@app.route('/production', methods=['GET', 'POST'])
def production():
    if request.method == 'POST':
        new_production = ProductionTracking(
            sheet_number=request.form['sheet_number'],
            date=datetime.strptime(request.form['date'], '%Y-%m-%d').date(),
            lot_number=request.form['lot_number'],
            preparation_number=request.form['preparation_number'],
            ingredients=request.form['ingredients'],
            preparation=request.form['preparation'],
            production_visa=request.form['production_visa'],
            quality_visa=request.form['quality_visa']
        )
        db.session.add(new_production)
        db.session.commit()
        return redirect(url_for('production_list'))
    return render_template('production.html')

@app.route('/production_list')
def production_list():
    productions = ProductionTracking.query.all()
    return render_template('production_list.html', productions=productions)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run()