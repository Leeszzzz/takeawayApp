package com.takeaway.entity;

import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import java.math.BigDecimal;
import lombok.Getter;
import lombok.Setter;

@Getter
@Setter
@TableName("option_item")
public class OptionItem {
    @TableId
    private Long id;
    private Long groupId;
    private String name;
    private BigDecimal priceDelta;
    private Integer selected;
}
