package com.takeaway.entity;

import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Getter;
import lombok.Setter;

@Getter
@Setter
@TableName("dish_option_group")
public class DishOptionGroup {
    private Long dishId;
    private Long groupId;
}
