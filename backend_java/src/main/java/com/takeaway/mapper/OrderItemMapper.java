package com.takeaway.mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.takeaway.entity.OrderItem;
import java.util.List;
import org.apache.ibatis.annotations.Select;

public interface OrderItemMapper extends BaseMapper<OrderItem> {
    @Select("""
            select i.* from order_item i join order_info o on i.order_id = o.id
            where o.user_id = #{userId} and i.id = #{id}
            """)
    OrderItem findOwned(long userId, long id);

    @Select("""
            select i.* from order_item i join order_info o on i.order_id = o.id
            where o.user_id = #{userId} and i.number > 0
            """)
    List<OrderItem> findHistoryItems(long userId);

    @Select("""
            select i.* from order_item i join order_info o on i.order_id = o.id
            where o.user_id = #{userId} and i.order_id = #{orderId} and i.number > 0
            """)
    List<OrderItem> findByOrder(long userId, long orderId);

    @Select("select * from order_item where order_id = #{orderId} and dish_id = #{dishId} limit 1")
    OrderItem findByDish(long orderId, long dishId);
}
