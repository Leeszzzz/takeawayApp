package com.takeaway.mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.takeaway.entity.OrderInfo;
import org.apache.ibatis.annotations.Select;

public interface OrderInfoMapper extends BaseMapper<OrderInfo> {
    @Select("select * from order_info where user_id = #{userId} and id = #{id}")
    OrderInfo findOwned(long userId, long id);
}
