from langchain.tools import tool, ToolRuntime
from core.db import SessionLocal
from service.dish_service import DishService
from service.order_service import OrderService
from schema.agent_schema import UserContext

dish_service = DishService()
order_service = OrderService()


@tool
def query_dish():
    """查询所有菜品"""
    with SessionLocal() as db:
        dishes = dish_service.get_dish_all(db)
        return list(dish.to_dict() for dish in dishes)


@tool
def query_order_by_user_id(runtime: ToolRuntime[UserContext]):
    """查询此用户所有订单"""
    with SessionLocal() as db:
        user_id = runtime.context.user_id
        orders = order_service.get_orders_by_user_id(user_id, db)
        return list(order.to_dict() for order in orders)


@tool
def query_items_by_order_id(order_id, runtime: ToolRuntime[UserContext]):
    """
    根据order_id查询订单物品
    Args:
        order_id:所要查订单id
    """
    with SessionLocal() as db:
        user_id = runtime.context.user_id
        order = order_service.get_order_by_user_id_and_order_id(user_id, order_id, db)
        if order:
            items = order_service.get_items_by_order_id(order_id, user_id, db)
            return list(item.to_dict() for item in items)
        else:
            return "订单不存在或无权访问"
