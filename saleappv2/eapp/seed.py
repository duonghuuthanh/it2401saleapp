from eapp import app, db
from eapp.models import User, Product, UserRoleEnum, Category

if __name__ == '__main__':
    with app.app_context():
        db.create_all()


        import hashlib
        if User.query.filter(User.user_role==UserRoleEnum.ADMIN).count() == 0:
            u = User(name='admin', username='admin',
                     password=str(hashlib.md5('123456'.encode('utf-8')).hexdigest()),
                     user_role=UserRoleEnum.ADMIN)
            db.session.add(u)
            db.session.commit()

        if Category.query.count() == 0:
            c1 = Category(name='Mobile')
            c2 = Category(name='Tablet')
            c3 = Category(name='Laptop')
            c4 = Category(name='Desktop')

            db.session.add_all([c1, c2, c3, c4])
            db.session.commit()

        if Product.query.count() == 0:
            products = [{
                "name": "iPhone 7 Plus",
                "description": "Apple, 32GB, RAM: 3GB, iOS13",
                "price": 17000000,
                "image":
                    "https://res.cloudinary.com/dxxwcby8l/image/upload/v1647056401/ipmsmnxjydrhpo21xrd8.jpg",
                "category_id": 1
            }, {
                "name": "iPad Pro 2025",
                "description": "Apple, 128GB, RAM: 6GB",
                "price": 37000000,
                "image":
                    "https://res.cloudinary.com/dxxwcby8l/image/upload/v1646729533/zuur9gzztcekmyfenkfr.jpg",
                "category_id": 2
            }, {
                "name": "Galaxy S26",
                "description": "Samsung, 64GB, RAML: 6GB",
                "price": 35000000,
                "image":
                    "https://res.cloudinary.com/dxxwcby8l/image/upload/v1647248722/r8sjly3st7estapvj19u.jpg",
                "category_id": 1
            }, {
                "name": "iPhone 18 Pro Max",
                "description": "Apple, 32GB, RAM: 3GB, iOS13",
                "price": 27000000,
                "image":
                    "https://res.cloudinary.com/dxxwcby8l/image/upload/v1647056401/ipmsmnxjydrhpo21xrd8.jpg",
                "category_id": 1
            }, {
                "name": "iPad Pro 2026",
                "description": "Apple, 128GB, RAM: 6GB",
                "price": 47000000,
                "image":
                    "https://res.cloudinary.com/dxxwcby8l/image/upload/v1646729533/zuur9gzztcekmyfenkfr.jpg",
                "category_id": 2
            }, {
                "name": "Galaxy Note 12 Plus",
                "description": "Samsung, 64GB, RAML: 6GB",
                "price": 24000000,
                "image":
                    "https://res.cloudinary.com/dxxwcby8l/image/upload/v1647248722/r8sjly3st7estapvj19u.jpg",
                "category_id": 1
            }, {
                "name": "iPhone 13 Pro Max",
                "description": "Apple, 32GB, RAM: 3GB, iOS13",
                "price": 27000000,
                "image":
                    "https://res.cloudinary.com/dxxwcby8l/image/upload/v1647056401/ipmsmnxjydrhpo21xrd8.jpg",
                "category_id": 1
            }, {
                "id": 2,
                "name": "iPad Pro 2024",
                "description": "Apple, 128GB, RAM: 6GB",
                "price": 27000000,
                "image":
                    "https://res.cloudinary.com/dxxwcby8l/image/upload/v1646729533/zuur9gzztcekmyfenkfr.jpg",
                "category_id": 2
            }, {
                "id": 3,
                "name": "Galaxy S25",
                "description": "Samsung, 64GB, RAML: 6GB",
                "price": 24000000,
                "image":
                    "https://res.cloudinary.com/dxxwcby8l/image/upload/v1647248722/r8sjly3st7estapvj19u.jpg",
                "category_id": 1
            }]

            for p in products:
                p1 = Product(name=p['name'], description=p['description'], price=p['price'],
                             image=p['image'], category_id=p['category_id'])
                db.session.add(p1)

            db.session.commit()