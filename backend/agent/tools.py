from langchain.tools import tool ,ToolRuntime
from core.db import get_db
from service.dish_service import DishService
from service.order_service import OrderService
from schema.agent_schema import UserContext

dish_service = DishService()
order_service = OrderService()


@tool
def query_dish():
    """查询所有菜品"""
    db = next(get_db())
    try:
        dishes = dish_service.get_dish_all(db)
        return list(dish.to_dict() for dish in dishes)
    finally:
        db.close()


@tool
def query_order_by_user_id(runtime:ToolRuntime[UserContext]):
    """根据userId查询订单"""
    db = next(get_db())
    user_id = runtime.context.user_id
    try:
        orders = order_service.get_orders_user_id(user_id, db)
        return list(order.to_dict() for order in orders)
    finally:
        db.close()

@tool
def query_items_by_order_id(order_id,runtime:ToolRuntime[UserContext]):
    """
    根据order_id查询订单物品
    Args:
        order_id:所要查订单id
    """
    db = next(get_db())
    user_id = runtime.context.user_id
    order_ids_tuple = order_service.get_order_ids_by_user_id(user_id, db)
    order_ids_real = list(order_id_tuple[0] for order_id_tuple in order_ids_tuple)
    if order_id not in order_ids_real:
        return "不可查询ta人订单"
    elif order_id in order_ids_real:
        items = order_service.get_items_by_order_id(order_id, db)
        return list(item.to_dict() for item in items)
    else:
        return "未知错误"