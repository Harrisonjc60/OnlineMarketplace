from flask import Flask, render_template, request, redirect, session
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, form
from wtforms.validators import DataRequired
from flask_bootstrap import Bootstrap


app = Flask(__name__)
bootstrap = Bootstrap(app)
app.config['SECRET_KEY'] = "top secret password don't tell anyone this"

# All items
items = [
    { "id": 1, "name": "MacBook Air 13-inch", "price": 999,
      "description": "Capable laptop with the powerful M4 chip.",
      "information": "A lightweight and portable laptop with impressive performance. This entry level macbook will still outperform rivals and offer a great experience for most tasks. Ideal for everyday tasks and more. Battery life is also very good, making this a solid choice for most users.",
      "image": "img1.jpeg",
      "impact": 150},

    { "id": 2, "name": "MacBook Air 15-inch", "price": 1099,
      "description": "Large screen laptop with the powerful M4 chip.",
      "information": "The 15-inch MacBook Air offers a large display and enhanced performance over rivals. It can handle a variety of everyday tasks. Increased battery life makes this a soild choice. The larger screen is great for media consumption and productivity, but it may be less portable than the 13-inch model.",
      "image": "img2.webp",
      "impact": 200},

    { "id": 3, "name": "MacBook Pro", "price": 1599,
      "description": "High-end laptop for heavy workloads.",
      "information": "High-performance laptop designed for professionals and power users. It can (and will) handle demanding tasks with ease. The MacBook Pro offers a stunning display, excellent build quality, and a long battery life. It is ideal for creative professionals, developers, and anyone who needs top-tier performance.",
      "image": "img3.jpg",
      "impact": 300},

    {"id": 4, "name": "iPad mini", "price": 499,
     "description": "Bite sized tablet with excellent performance.",
     "information": "Is it an iPad? Is it an iphone?... The iPad mini offers a compact design and powerful performance. It is perfect for users who want a portable device for media consumption, reading, and light productivity tasks. The iPad mini is also great for gaming and offers a great experience for its size.",
     "image": "img4.jpg",
     "impact": 100},

    { "id": 5, "name": "iPad Pro", "price": 799,
      "description": "The tablet for pros.",
      "information": "Powerful tablet that offers a great experience for creative professionals and power users. The iPad Pro features a stunning display, excellent performance, and support for the Apple Pencil, making it ideal for artists, designers, and anyone who needs a versatile tablet for work and play. Honestly, just buy a macbook...",
      "image": "img5.jpg",
      "impact": 250},

    { "id": 6, "name": "iPad 9th Gen", "price": 249,
      "description": "Affordable tablet - Not great.",
      "information": "Perfect for casual users and anyone looking for a reliable tablet without breaking the bank. It offers decent performance for everyday tasks and media consumption, but may struggle with more demanding applications. The iPad 9th Gen is a solid choice for those who want an affordable tablet for basic use.",
      "image": "img6.jpg",
      "impact": 90},

    { "id": 7, "name": "iPhone 17 Pro", "price": 999,
     "description": "The latest and greatest iPhone.",
     "information": "Ever wanted an orange iPhone? Me neither. Nobody ever has. This iPhone offers cutting-edge technology and features and is orange. Offering a stunning display and advanced camera systems, the iPhone 17 Pro is perfect for users who want a smartphone that is also orange. (Please note, display is NOT orange however it can be used to display a wide range of colours such as orange.)",
     "image": "img7.jpg",
     "impact": 200},

    { "id": 8, "name": "iPhone 17", "price": 799,
     "description": "The latest and second greatest iPhone.",
     "information": "Just incase the (identical) iPhone 16 was too cheap for you, here's a significanly more expensive version! Offering a great balance of performance and no affordability. It is perfect for users who want a reliable device for everyday tasks. The iPhone 17 provides a great experience for most users, but it may not have all the advanced features of the Pro model.",
     "image": "img8.jpg",
     "impact": 150},

    { "id": 9, "name": "iPhone 17e", "price": 499,
     "description": "The latest and worst-est iPhone.",
     "information": "Just bad enough to be a terrible option, just costly enough to be an expensive option. A win win! (for apple). Offering decent performance and essential features at an affordable price. Perfect for users who want a reliable device for everyday tasks without breaking the bank.",
     "image": "img9.jpg",
     "impact": 95},

    { "id": 10, "name": "iPhone SE", "price": 399,
     "description": "Please... please dont buy this one.",
     "information": "A great option for users who want a compact and affordable smartphone and hate every aspect of their lives. We will pay you to take this off our hands. Offering decent performance for basic tasks, the iPhone SE is perfect for those who want a reliable device without the latest features.",
     "image": "img10.jpg",
     "impact": 120}
]

# Form
class OpinionForm(FlaskForm):
    opinion = StringField('Quantity:')
    submit = SubmitField('Add to Basket')


# Ensure basket exists in session
def get_basket():
    if 'basket' not in session:
        session['basket'] = []
    return session['basket']


# Add item to basket
def add_to_basket(item_id, quantity):

    basket = get_basket()

    item = next((i for i in items if i["id"] == item_id), None)

    if not item:
        return

    for b_item in basket:
        if b_item["id"] == item_id:
            b_item["quantity"] += quantity
            break
    else:
        basket.append({
            "id": item["id"],
            "name": item["name"],
            "price": item["price"],
            "quantity": quantity
        })

    session['basket'] = basket

# Single item page
@app.route('/item/<int:item_id>', methods=["GET", "POST"])
def singleItem(item_id):

    form = OpinionForm()

    item = next((i for i in items if i["id"] == item_id), None)

    if not item:
        return redirect('/')

    # Add items to basket
    if request.method == "POST":

        itemId = int(request.form.get('item_id'))

        try:
            # Default to 1 if input is empty
            value = form.opinion.data.strip()
            quantity = 1 if value == "" else int(value) 

            if quantity < 1:
                quantity = 1

        except:
            quantity = 1

        add_to_basket(itemId, quantity)

        return redirect('/basket')


    return render_template("singleitem.html", item=item, form=form)

# Gallery page / Home
@app.route('/', methods=["GET", "POST"])
def galleryPage():
    form = OpinionForm()

    # Sort by logic
    sort = request.args.get('sort', 'id')
    sorted_items = sorted(items, key=lambda x: x[sort])

    if sort == 'price':
        sorted_items = sorted(items, key=lambda x: x['price'])
    elif sort == 'name':
        sorted_items = sorted(items, key=lambda x: x['name'].lower())
    elif sort == 'impact':
        sorted_items = sorted(items, key=lambda x: x['impact'])
    else:
        sorted_items = sorted(items, key=lambda x: x['id'])


    # Add items to basket
    if request.method == "POST":

        itemId = int(request.form.get('item_id'))

        try:
            # Default to 1 if input is empty
            value = form.opinion.data.strip()
            quantity = 1 if value == "" else int(value)

            if quantity < 1:
                quantity = 1

        except:
            quantity = 1

        add_to_basket(itemId, quantity)

        return redirect('/basket')


    return render_template('index.html', items=sorted_items, form=form)

# Basket page
@app.route('/basket')
def basketPage():
    basket = get_basket()

    total = sum(item["price"] * item["quantity"] for item in basket)

    return render_template('basket.html', basket=basket, total=total)

# Remove item from basket
@app.route('/remove', methods=["POST"])
def remove():
    basket = get_basket()
    item_id = int(request.form.get("item_id"))

    basket = [item for item in basket if item["id"] != item_id]
    session['basket'] = basket

    return redirect('/basket')

# Checkout page
@app.route('/checkout', methods=["GET", "POST"])
def checkout():
    error = None
    success = False

    if request.method == "POST":
        name = request.form.get("name")
        address = request.form.get("address")
        card = request.form.get("card")

        clean_card = card.replace(" ", "").replace("-", "") # Remove spaces and dashes for validation

        #  Form validation
        if not clean_card.isdigit() or len(clean_card) != 16:
            error = "Card number must be 16 digits."

        else:
            # Simplified checkout 
            session['basket'] = []
            success = True

    return render_template("checkout.html", error=error, success=success)

if __name__ == '__main__':
    app.run(debug=True)