package com.takeaway.entity;

import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Getter;
import lombok.Setter;

@Getter
@Setter
@TableName("option_group")
public class OptionGroup {
    @TableId
    private Long id;
    private Long dishId;
    private String name;
    private Integer type;
    private Integer maxSelect;
    private Integer minSelect;
}
