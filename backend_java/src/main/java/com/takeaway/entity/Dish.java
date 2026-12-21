package com.takeaway.entity;

import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import java.math.BigDecimal;
import lombok.Getter;
import lombok.Setter;

@Getter
@Setter
@TableName("dish")
public class Dish {
    @TableId
    private Long id;
    private Long merchantId;
    private String name;
    private BigDecimal price;
    private String image;
    private String info;
    private Integer classificationId;
    private String type;
}
