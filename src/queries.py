import sqlalchemy as sa
import sqlalchemy.orm as so

from src.models import Customer, Order, OrderItem, Product


def paginated_orders(start, length, sort, search):
    total = sa.func.sum(OrderItem.quantity * OrderItem.unit_price).label(None)
    query = (
        sa.select(Order, total, Customer)
        .options(so.selectinload(Order.customer))
        .join(Order.customer)
        .join(Order.order_items)
        .join(OrderItem.product)
        .group_by(Order, Customer)
        .distinct()
    )
    
    if search:
        query = query.where(
            sa.or_(
                Customer.name.ilike(f"%{search}%"),
                Product.name.ilike(f"%{search}%")
            )
        )
    
    if sort:
        order = []
        for s in sort.split(","):
            direction = s[0]
            name = s[1:]
            if name == "customer":
                column = Customer.name
            elif name == "total":
                column = total
            else:
                column = getattr(Order, name)
            if direction == '-':
                column = column.desc()
            order.append(column)
        if not order:
            order = [Order.timestamp.desc()]
        query = query.order_by(*order)
            
        
    query = query.offset(start).limit(length)
    return query

def total_orders(search):
    if not search:
        return sa.select(sa.func.count(Order.id))
    return (
        sa.select(sa.func.count(sa.distinct(Order.id)))
        .join(Order.customer)
        .join(Order.order_items)
        .join(OrderItem.product)
        .where(
            sa.or_(
                Customer.name.ilike(f"%{search}%"),
                Product.name.ilike(f"%{search}%")
            )
        )
    )